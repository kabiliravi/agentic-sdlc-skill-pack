"""Offline-first product wizard. All remote work is delegated to the DevOps adapter."""
import copy
import json
import subprocess
import sys
import os
from pathlib import Path
from runtime import UI, Jump, ui as console
from preflight import REQUIRED, discover
from product_plan import (compare, preset, allowed, validate, estimate, report, export, backlog,
                          LICENSES, OPTIONS, TOOLS, NUMBERS)

HERE = Path(__file__).resolve().parents[1]
KEYS = 'ABCDEFGHIJKLMNOPQRSTUWY123456789'
STEPS = ['Name and scope','License and access','Choose services','Plan work','Estimate cost','Review and export']


def choose(ui, title, options, current=None):
    options = list(options)
    if current in options:
        options.remove(current)
        options.insert(0,current)
    rows = [(KEYS[i], '>', ('* ' if value == current else '') + value) for i,value in enumerate(options)]
    key = ui.menu(title, rows + [('0','<','Back to previous menu')])
    if key == '0':
        raise Jump('BACK')
    return options[KEYS.index(key)]


def number(ui, label, old, money=False):
    while True:
        raw = ui.ask(label, default=str(old))
        try:
            value = float(raw) if money else int(raw)
            if int(label in ('Seats','Months')) <= value <= (1000000 if money else 10000000):
                return value
        except ValueError:
            pass
        print('Enter a non-negative amount. Seats and months must be positive whole numbers.')


def policy():
    import skill_ai
    # This launcher is a separate process. Restrict @ and /ai as well as direct review.
    skill_ai.PROVIDERS = {'H': skill_ai.PROVIDERS['H']}


class Builder:
    def __init__(self, ui):
        self.ui = ui
        self.plan = ui.data.get('plan',preset())
        self.text = ['', '', '']
        self.step = int(ui.data.get('step',0))
        self.file = ui.data.get('bundle','')

    def commit(self, plan):
        validate(plan)
        self.ui.remember('plan', plan)
        self.plan = plan

    def identity(self):
        ui = self.ui
        slug = ui.ask('Product slug',default=self.plan['product'])
        if slug != self.plan['product']:
            fresh = preset(slug)
            if ui.ask('Replace current draft and clear session text? Type NEW') != 'NEW':
                return
            self.commit(fresh)
            self.text = ['','','']
            self.file = ''
            ui.remember('bundle','')
        for k, label in [('owner','GitHub login or organization (blank for local planning)'),('project','Project title')]:
            self.commit(dict(self.plan, **{k:ui.ask(label,default=self.plan[k])}))
        self.text[0] = ui.edit('MVP brief and acceptance criteria | no secrets',self.text[0],8000)

    def access(self):
        print('Public source is visible to everyone. A private repo does not define usage rights.')
        print('Undecided = private hold. EULA / Custom = bring approved terms, no automatic legal drafting.')
        print('Review terms at https://choosealicense.com/licenses/ and https://spdx.org/licenses/')
        print('Public release of custom or proprietary terms requires manual review.')
        license_id = choose(self.ui,'License | confirm terms separately',LICENSES,self.plan['license'])
        self.commit(dict(self.plan, license=license_id))
        visibility = choose(self.ui,'Repository visibility',['private','public'],self.plan['visibility'])
        self.commit(dict(self.plan,visibility=visibility))

    def services(self):
        ui = self.ui
        print('Custom enables third-party planning. Returning to GitHub only resets incompatible selections.')
        mode = choose(ui,'Stack preset | GitHub only limits external services',['GitHub only','Custom stack'],self.plan['mode'])
        p = copy.deepcopy(self.plan)
        p['mode'] = mode
        for k,v in p['stack'].items():
            if v not in allowed(p,k):
                p['stack'][k] = OPTIONS[k][0]
        self.commit(p)
        while True:
            options = ['Done and continue']+[f'{k} / {v}' for k,v in self.plan['stack'].items()]
            idx = options.index(choose(ui,'Services | Enter on Done accepts current choices',options))
            if not idx:
                return
            k = list(OPTIONS)[idx-1]
            try:
                choices = allowed(self.plan,k)
                labels = []
                for name in choices:
                    rate, unit, *_ = TOOLS.get(name,(0,'software'))
                    rate = self.plan['rates'].get(name,rate)
                    labels.append(f'{name} | USD {rate:g}/{unit}')
                index = labels.index(choose(ui,k+' | estimated allowances',labels,labels[choices.index(self.plan['stack'][k])]))
                p = copy.deepcopy(self.plan)
                p['stack'][k] = choices[index]
                self.commit(p)
            except Jump as nav:
                if str(nav) not in ('BACK','/back','/BACK'):
                    raise

    def work(self):
        for index,key in enumerate(('Feature tracking','Issue tracking'),1):
            if self.plan['stack'][key]!='None':
                initial = self.text[index]
                if not initial and self.plan['product']=='agentic-website-builder':
                    initial = ('Generate a website from a brief\nPreview a responsive page\nExport a static site'
                               if index==1 else 'Test keyboard navigation\nReview generated markup before publishing')
                self.text[index] = self.ui.edit(key+' | one public-safe title per line',initial,6000)
        backlog(self.plan,*self.text[1:])

    def budget(self):
        while True:
            _,monthly,total = estimate(self.plan)
            key = self.ui.menu(f'USD {monthly:.2f}/mo | {total:.2f} over plan | estimates only',[
                ('A','>','Adjust seats, months, CI minutes, labor and budget'),
                ('B','>','Override provider rate'),('C','>','Compare all vendor rates and developer links'),
                ('M','>','Model alternatives by phase and monthly difference'),
                ('P','>','Preview estimate breakdown'),('N','>','Next step')])
            if key=='N':
                return
            if key=='M':
                console.show_help('Change one decision',compare(self.plan))
            elif key=='P':
                console.show_help('Plan and cost', report(self.plan))
            elif key=='C':
                lines = ['Planning inputs, not price quotes. USD per seat/month, environment/month or account/month.',
                         'Included assumes free quota. Usage is extra. Domain cost is per year.',
                         'Verify API access and current rates. Some registrars require manual setup.']
                for name,(rate,unit,url,price) in TOOLS.items():
                    lines += ['',f'{name}   {self.plan["rates"].get(name,rate):g} / {unit}',url,price]
                console.show_help('Provider comparison','\n'.join(lines))
            elif key=='A':
                for name in NUMBERS:
                    p = copy.deepcopy(self.plan)
                    p['numbers'][name] = number(self.ui,name,p['numbers'][name])
                    self.commit(p)
            else:
                p = copy.deepcopy(self.plan)
                selected = dict.fromkeys(v for v in p['stack'].values() if v in TOOLS)
                name = choose(self.ui,'Set rate in USD for selected service',selected)
                rate,unit,*_ = TOOLS[name]
                p['rates'][name] = number(self.ui,name+' / '+unit,p['rates'].get(name,rate),True)
                self.commit(p)

    def review(self):
        items = backlog(self.plan,*self.text[1:])
        print('No editor text is restored after exit. Confirm brief and work items before export.')
        preview = report(self.plan)+'\nBrief\n'+self.text[0]+'\nWork items\n'+json.dumps(items,indent=2,ensure_ascii=False)
        console.show_help('Local draft | review before writing',preview)
        if self.ui.ask('Type WRITE to save new folder or Enter to keep editing')!='WRITE':
            return
        root = self.ui.ask('Existing private parent directory outside Git (blank cancels)')
        if root:
            parent = Path(root).expanduser().resolve(strict=True)
            if any((d/'.git').exists() for d in (parent,*parent.parents)):
                raise ValueError('Choose a private directory outside Git.')
            previous = parent/self.plan['product']/'product.json'
            if previous.is_file():
                print('Existing export found. No files replaced. Continuing with the saved snapshot.')
                self.file = str(previous)
                self.ui.remember('bundle',self.file)
                self.github(previous)
                return
            dest = export(root,self.plan,self.text[0],items)
            self.file = str(dest/'product.json')
            self.ui.remember('bundle',self.file)
            self.ui.event('draft_verified')
            print('Planning files saved to',dest,'| No repository created yet.')
            if self.plan['mode']=='GitHub only':
                key = self.ui.menu('Next: Git repository setup',[
                    ('G','>','Continue to GitHub creation or offline local Git'),
                    ('B','<','Keep planning files only')])
                if key=='G':
                    self.github(dest/'product.json')

    def github(self, exported=None):
        print('Administration uses an exported snapshot. Export changes first. The brief stays local. Titles can be published.')
        path = exported or self.ui.ask('Existing product folder or product.json',default=self.file)
        if not path:
            return
        snapshot = Path(path).expanduser().resolve(strict=True)
        if snapshot.is_dir():
            snapshot = snapshot/'product.json'
        if snapshot.stat().st_size > 200000:
            raise ValueError('Select a product builder export.')
        if json.loads(snapshot.read_text('utf8'))['plan'] != self.plan:
            print('Selected export differs from the current plan. Verify its owner, name and visibility in the preview.')
        base = os.environ.get('AGENTIC_DEVOPS_ROOT')
        root = Path(base).expanduser().resolve() if base else next(
            (d.parent/'agentic-devops' for d in HERE.parents if d.name=='agentic-sdlc-skill-pack'), None)
        if not root:
            print('Set AGENTIC_DEVOPS_ROOT to the trusted DevOps checkout.')
            return
        adapter = root/'.agents/skills/cicd/github/scripts/product_github.py'
        if not adapter.is_file():
            print('Open GitHub > M in the trusted DevOps checkout and select',path)
            return
        print('DevOps adapter',adapter)
        print('OPEN checks GitHub immediately. Review each write separately.')
        if self.ui.ask('Type OPEN to start this trusted local adapter')=='OPEN':
            subprocess.run([sys.executable,'-B',str(adapter),str(snapshot),'--guided'],check=True)

    def wizard(self):
        if self.step==5 and self.file and Path(self.file).is_file() and self.plan['mode']=='GitHub only':
            print('Saved product export:',self.file)
            next_action = self.ui.menu('Continue product setup',[
                ('G','>','Resume GitHub launch from saved export'),
                ('E','>','Review or export a different draft'),('B','<','Back')])
            if next_action=='G':
                self.github(self.file)
                return
            if next_action=='B':
                return
        while True:
            i = self.step
            name = STEPS[i]
            rows = [('E','>','Edit '+name), ('N','>','Next step' if i<5 else 'Finish wizard'),
                    ('P','<','Previous step'),('B','<','Back to administration')]
            hints = ['Choose your GitHub account and a short product name. Use Ctrl+O to accept a brief.',
                     'Keep private until publication and distribution rights are agreed.',
                     'GitHub only is ready. Choose Custom stack to compare outside services.',
                     'One title per line. Review suggestions or edit them before exporting.',
                     'Open M in the calculator to compare alternatives, N to continue.',
                     'Choose E to preview. WRITE creates local files only.']
            print(hints[i])
            key = self.ui.menu(f'{self.plan["product"]} | {i+1}/6 | {name}',rows)
            if key=='B' or (key=='N' and i==5):
                return
            if key=='E':
                try:
                    self.actions()[i]()
                except Jump as nav:
                    if str(nav).upper().strip('/')=='BACK':
                        continue
                    raise
                if i==5:
                    return
            self.step = max(0,i+(-1 if key=='P' else 1))
            self.ui.remember('step',self.step)

    def actions(self):
        return [self.identity,self.access,self.services,self.work,self.budget,self.review]

    def run(self):
        ui = self.ui
        shortcuts = 'ILSBCE'
        while True:
            try:
                print('Product builder | G checks GitHub and publishes a reviewed draft | Copilot only')
                rows = [('W','>','Wizard / resume step '+str(self.step+1))]
                rows += [(k,'>',title) for k,title in zip(shortcuts,STEPS)]
                rows += [('G','>','GitHub administration from export'),('D','>','Discover Git and gh'),
                         ('H','>','Help and recovery'),('F','-','Forget saved plan and clear editor')]
                key = ui.workflow(self.plan['product']+' / '+self.plan['mode'],rows,transient=('G','E','F'))
                if key in shortcuts:
                    self.actions()[shortcuts.index(key)]()
                elif key=='W':
                    self.wizard()
                elif key=='G':
                    self.github()
                elif key=='F':
                    self.__init__(ui)
                elif key=='D':
                    ui.prerequisites(REQUIRED, discover())
                    ui.event('discovery')
                elif key=='H':
                    console.show_help('Product builder',(HERE/'README.md').read_text('utf8'))
            except Jump:
                continue
            except (OSError,ValueError,KeyError,TypeError,subprocess.SubprocessError) as exc:
                print('Review inputs and existing drafts before retrying.', str(exc) if isinstance(exc,ValueError) else type(exc).__name__)


if __name__=='__main__':
    policy()
    try:
        Builder(UI(HERE.name)).run()
    except (KeyboardInterrupt, EOFError):
        print('Stopped. Review saved drafts before continuing.')
