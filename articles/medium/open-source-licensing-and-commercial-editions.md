# Can I release my software under the GPL and still build a commercial edition?

**Nasim Kabiliravi** · December 27, 2026 · [Email](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi)

*How I’m evaluating open-source licensing, enterprise features and the rights customers need when my development tools generate software for them.*

![One codebase branches into an open community workshop and a commercial office building.](open-source-licensing-and-commercial-editions.png)

A developer uses my Agentic SDLC Skill Pack to start a commercial website builder. The wizard creates a repository, writes a GitHub Actions workflow and copies a runnable Python skill into the project. Six months later, the developer wants to sell that product to a customer who requires a private, on-premises installation.

What license applies to the files my tool put in that repository?

That question matters just as much to me as whether I can sell an enterprise edition of my own tools. I want developers to know what they can ship. I also want to leave room for a business built around the software I maintain.

The two projects behind this decision are the [Agentic SDLC Skill Pack](https://github.com/kabiliravi/agentic-sdlc-skill-pack) and [Agentic DevOps](https://github.com/kabiliravi/agentic-devops). At the time of writing, both projects identified their license as **LGPL-3.0-or-later**. I was considering a move to the GNU General Public License and a future commercial offering with additional capabilities.

**The short answer is yes, provided I hold the rights needed for each edition.** I can offer code I own under the GPL and separately license that same code under commercial terms. I can also write additional proprietary features. The critical questions are who controls each component, what earlier recipients can still do, and what I actually deliver to a customer.

**Update:** Both community projects have since adopted GPL-3.0-only for new distributions. See the [current licensing guide](../../legal/README.md).

This is a planning document, not a license change, a commercial offer or legal advice. The examples assume version 3 of the GNU licenses unless stated otherwise. A lawyer familiar with the relevant jurisdictions should review the rights and agreements before a commercial release.

## 1. Owning the repository and owning the code

A GitHub administrator can merge a pull request, change repository visibility and publish a release. Those permissions tell me who controls the repository. Copyright determines who can authorize copying, modification and distribution of the material inside it.

If I wrote the original implementation and retained the relevant rights, I can generally grant different permissions to different recipients. A community user might receive my code under the GPL. A software vendor might purchase a separate agreement allowing it to embed that same code in a closed-source product.

The commercial customer needs a clear grant covering the code it will actually receive. My signature cannot grant proprietary rights over someone else’s contribution unless that person or organization has given me the necessary authority.

Before relying on sole ownership, I would answer four questions.

1. Did I create any part of the project under an employment, consulting or client agreement that assigns intellectual property elsewhere?
2. Who wrote the accepted patches, templates, sample projects, diagrams and documentation?
3. Which files came from dependencies, tutorials, other repositories or generated suggestions?
4. Can I document why each component may be distributed under the terms I plan to offer?

A Git history is a useful starting point. It rarely answers all four questions.

## 2. What changes when a release moves from LGPL to GPL?

Consider an illustrative release history. The version numbers below describe a possible future, not the projects’ actual release schedule.

```text
+----------------+------------------------+--------------------------------+
| Release        | Terms offered          | What a recipient can keep      |
|                |                        | doing                          |
+================+========================+================================+
| 1.0 Community  | LGPL-3.0-or-later      | Use, modify and redistribute   |
|                |                        | that release under its         |
|                |                        | applicable terms               |
+----------------+------------------------+--------------------------------+
| 2.0 Community  | GPL-3.0-only, assuming | Maintain and distribute a      |
|                | the necessary rights   | compliant fork of 2.0          |
+----------------+------------------------+--------------------------------+
| 3.0 Community  | GPL community license  | Use the new public release     |
|                |                        | under its stated terms         |
+----------------+------------------------+--------------------------------+
| 3.0 Enterprise | Separate commercial    | Exercise the commercial rights |
|                | agreement              | granted for the covered        |
|                |                        | components                     |
+----------------+------------------------+--------------------------------+
```

The first release remains significant. Someone who received version 1.0 under LGPL can keep maintaining it under those terms. They can publish improvements, charge for support and compete with later editions. Removing the old repository or changing the license on the main branch does not erase those permissions.

The [GPL v3, sections 2, 8 and 10](https://choosealicense.com/licenses/gpl-3.0/) explains the duration of granted rights, termination for violations and automatic licensing of downstream recipients. A compliant recipient’s rights generally survive a later business decision by the original developer.

There is a useful technical detail here. [LGPL v3](https://choosealicense.com/licenses/lgpl-3.0/) incorporates GPL v3 and adds permissions. [GPL v3 section 7](https://choosealicense.com/licenses/gpl-3.0/) generally permits removal of additional permissions from a copy being conveyed. That can provide a route to distributing qualifying LGPL v3 code under GPL v3. It does **not** grant the broader rights required to put someone else’s contribution under a proprietary EULA.

I would review each component’s notices, exceptions and version options before deciding on a repository-wide identifier.

## 3. How the license choice affects a customer

Imagine a company that wants to use my technology in three ways. It runs the CLI internally, embeds a modified runtime in an appliance sold to clients, and operates a hosted automation service. Those activities raise different questions.

```text
+--------------+--------------+-----------------------+----------------------+
| License      | Internal use | Distribution to       | Hosted use           |
|              |              | customers             |                      |
+==============+==============+=======================+======================+
| MIT          | Commercial   | Proprietary           | No network           |
|              | use allowed  | distribution          | source-sharing       |
|              |              | generally possible    | condition            |
|              |              | with required notices |                      |
+--------------+--------------+-----------------------+----------------------+
| Apache-2.0   | Commercial   | Preserve required     | No network           |
|              | use allowed  | notices, mark         | source-sharing       |
|              |              | relevant changes and  | condition            |
|              |              | review patent terms   |                      |
+--------------+--------------+-----------------------+----------------------+
| LGPL v3      | Commercial   | Changes to covered    | No separate network  |
|              | use allowed  | library code and      | source-sharing       |
|              |              | distribution of       | condition            |
|              |              | combined works carry  |                      |
|              |              | conditions            |                      |
+--------------+--------------+-----------------------+----------------------+
| GPL v3       | Commercial   | Conveying covered     | Remote interaction   |
|              | use allowed  | software can require  | alone generally does |
|              |              | GPL rights and        | not trigger source   |
|              |              | corresponding source  | distribution         |
+--------------+--------------+-----------------------+----------------------+
| AGPL v3      | Commercial   | Strong copyleft       | Section 13 adds a    |
|              | use allowed  | obligations on        | source offer for     |
|              |              | distribution          | users interacting    |
|              |              |                       | remotely with a      |
|              |              |                       | modified version     |
+--------------+--------------+-----------------------+----------------------+
| Proprietary  | Depends on   | Redistribution,       | Hosting, service and |
| agreement    | the grant    | embedding and seat    | customer rights      |
|              |              | limits can be         | depend on the        |
|              |              | negotiated            | contract             |
+--------------+--------------+-----------------------+----------------------+
```

### LGPL and proprietary integration

The LGPL can make sense when the goal is widespread adoption as a reusable library. A vendor may be able to combine an LGPL library with a proprietary application while retaining proprietary terms for its own application code.

The details matter. Under [LGPL v3 section 4](https://choosealicense.com/licenses/lgpl-3.0/), distribution of a combined work can require notices, copies of license texts and a mechanism that lets recipients use a modified version of the library. A suitable shared-library mechanism is one possible route. Packaging a fixed copy inside a locked-down product deserves a separate review.

For these repositories, I would inspect how scripts are imported, copied, packaged and delivered. The word “library” in a product description does not settle the licensing analysis.

### GPL and distributed software

Suppose a vendor modifies the Agentic DevOps runtime, combines it with its own management software and ships the result to customers. If the result is a single covered work, distributing it under GPL v3 can require licensing the covered whole accordingly and providing corresponding source through a permitted method.

A vendor that wants different redistribution rights could purchase them from me if I control the necessary rights. A company that only runs an unmodified CLI internally may have little reason to buy such a license. It might still pay for support, integration or reliability.

The GPL does not automatically extend to every separate program delivered alongside covered software. [Sections 5 and 6](https://choosealicense.com/licenses/gpl-3.0/) address aggregates, covered works and distribution of object code. Whether particular components form a single work depends on how they interact and on applicable law.

### AGPL and hosted services

Suppose a provider modifies my orchestration server and sells access through a browser. Customers send requests and receive results. They never receive a copy of the server software.

With ordinary GPL v3, remote use alone generally does not require the provider to release those server modifications. Under [AGPL v3 section 13](https://choosealicense.com/licenses/agpl-3.0/), the modified program must prominently give users who interact with it remotely an opportunity to obtain its corresponding source over the network at no charge.

That does not automatically cover every independent service in the provider’s cloud account. It also does not prohibit a competing service. A competitor willing to comply can still charge customers.

For a hosted product, I would identify which program users interact with, where modifications occur and which components constitute the covered work before deciding whether AGPL advances my goals.

## 4. Three ways to build a business

### Dual licensing

I can offer substantially the same software under two sets of terms. A customer chooses the grant appropriate to its use.

```text
Code with documented licensing rights ----------+
                                                |
Third-party components                          |
  +--> Check terms for each distribution -------+
                                                |
                      --------------------------+
                      |
                      +--> Community release
                      |      +--> GPL or AGPL terms
                      |
                      +--> Commercial release
                             +--> Negotiated embedding and
                             |    redistribution rights
                             +--> Support and maintenance agreement
```

A commercial agreement might cover OEM redistribution, embedding in a proprietary application, maintenance commitments, support response times and negotiated warranties. Each promise has a cost. I would separate the price of additional software rights from the price of operating a support service.

For illustration, a developer subscription might cost $49 per month, a business plan $199 per month and an enterprise agreement $10,000 or more per year. An OEM agreement might depend on deployment volume. These figures are hypothetical. I would validate willingness to pay, support costs and AI usage before publishing prices.

### Open core

An open-core model keeps a useful community product available while reserving additional capabilities for paid editions. Dual licensing concerns the terms offered for code. Open core concerns which features each edition contains. The two approaches can coexist.

Here is one possible roadmap. It does not represent a promise of available features.

```text
+-------------------------------+-----------+--------------+-----------------+
| Capability                    | Community | Professional | Enterprise      |
+===============================+===========+==============+=================+
| Local SDLC and DevOps skills, | Included  | Included     | Included        |
| CLI and GitHub workflows      |           |              |                 |
+-------------------------------+-----------+--------------+-----------------+
| AI assistance with            | Included  | Included     | Included        |
| customer-selected providers   |           |              |                 |
+-------------------------------+-----------+--------------+-----------------+
| Visual workflow design and    | —         | Included     | Included        |
| team dashboards               |           |              |                 |
+-------------------------------+-----------+--------------+-----------------+
| Advanced orchestration and AI | —         | Included     | Included        |
| cost reports                  |           |              |                 |
+-------------------------------+-----------+--------------+-----------------+
| Centralized identity, SSO and | —         | —            | Included        |
| role management               |           |              |                 |
+-------------------------------+-----------+--------------+-----------------+
| Tenant isolation, policy      | —         | —            | Included        |
| enforcement and audit exports |           |              |                 |
+-------------------------------+-----------+--------------+-----------------+
| Managed secrets, high         | —         | —            | Included        |
| availability and private      |           |              |                 |
| deployment                    |           |              |                 |
+-------------------------------+-----------+--------------+-----------------+
| Support                       | Community | Optional     | Contracted      |
|                               |           |              | service levels  |
+-------------------------------+-----------+--------------+-----------------+
```

The community edition should deliver a complete result on its own. For example, an individual developer should be able to turn feedback into an issue, generate a test and run a workflow without needing a paid management portal.

An enterprise might pay because it needs to know which users can publish issues across 200 repositories, which model received a prompt and who approved a production deployment.

### Hosted services and support

I can sell hosting, monitoring, upgrades, implementation, training, migration, consulting, custom skills and incident response even when the software itself remains available under the GPL.

A customer may prefer a managed service because it has no team available to operate the platform. Another may require an on-premises installation and a maintenance contract. Neither purchase depends on preventing the customer from exercising rights it already has under an open-source license.

## 5. Contributions can determine whether dual licensing remains possible

Imagine a contributor adds a new deployment adapter and another developer rewrites part of the shared editor. I review both pull requests and merge them. A year later, an enterprise customer asks for those capabilities under a proprietary redistribution agreement.

If the only permission I received was the community license, I may lack authority to include their contributions on those terms. The size of a patch alone does not settle its copyright status. Even a small contribution can matter.

```text
+-------------------+------------------------+-----------------------------+
| Mechanism         | What it establishes    | What I would check          |
+===================+========================+=============================+
| Developer         | A contributor          | Whether the underlying      |
| Certificate of    | certifies the basis    | license already grants the  |
| Origin (DCO)      | for submitting work    | required rights             |
+-------------------+------------------------+-----------------------------+
| Contributor       | A contributor grants   | Whether sublicensing,       |
| License Agreement | specified permissions  | commercial redistribution,  |
| (CLA)             | while often retaining  | alternative terms and       |
|                   | ownership              | relevant patent rights are  |
|                   |                        | covered                     |
+-------------------+------------------------+-----------------------------+
| Copyright         | Specified copyright    | Scope, formalities,         |
| Assignment        | interests transfer to  | exceptions and rights       |
| Agreement (CAA)   | another party          | retained by the contributor |
+-------------------+------------------------+-----------------------------+
```

A [DCO sign-off](https://developercertificate.org/) alone generally does not give a maintainer a separate right to distribute GPL-only contributions under proprietary terms. The [Open Source Initiative FAQ](https://opensource.org/faq) explains contribution and licensing concepts. [Qt’s contribution agreement](https://www.qt.io/community/legal-contribution-agreement-qt) is a useful example to study.

If I pursue dual licensing, I would publish the commercial intent before asking people to contribute. I would have counsel prepare individual and corporate agreements covering the permissions the business genuinely needs. The process should explain what contributors keep, what I receive and how the project records consent.

For existing contributions, I would check the terms in force when each contribution arrived. A new CLA does not retroactively cover earlier patches. Where rights are missing, the options include obtaining permission, excluding the component from the commercial build, using a suitable alternative or arranging an independent implementation with appropriate legal review.

## 6. Dependencies, AI-generated code and provenance

My tools can invoke Git, Docker and Jenkins, connect to hosted model APIs, import Python libraries and copy templates into new repositories. Treating all of those dependencies identically would obscure the real obligations.

```text
+-------------------------+------------------------------------------------+
| Relationship            | What I would record                            |
+=========================+================================================+
| Bundled library or      | Exact version, license, notices, modifications |
| vendored source         | and source obligations                         |
+-------------------------+------------------------------------------------+
| Imported package        | Dependency graph, linking or integration       |
|                         | method and distribution format                 |
+-------------------------+------------------------------------------------+
| External executable     | Whether I ship it, how it communicates and     |
|                         | which distribution terms apply                 |
+-------------------------+------------------------------------------------+
| Hosted API              | Vendor terms, authentication, data processing, |
|                         | retention and permitted uses                   |
+-------------------------+------------------------------------------------+
| AI-generated suggestion | Provider, applicable terms, significant human  |
|                         | edits, review and possible copied material     |
+-------------------------+------------------------------------------------+
| Documentation and media | Author, origin, reuse permission, attribution  |
|                         | and trademarks                                 |
+-------------------------+------------------------------------------------+
```

For the SDLC and DevOps projects, this review should cover the actual shipped versions of packages such as LangChain, LangGraph, CrewAI, AutoGen and provider SDKs. It should also cover container images, sample code, diagrams and anything downloaded during installation. A project name alone is insufficient evidence of its license.

I would generate a software bill of materials for each edition, keep a third-party notices file and investigate unknown licenses before release. [REUSE](https://reuse.software/) and [ScanCode Toolkit](https://github.com/aboutcode-org/scancode-toolkit) can help collect evidence. Automated scans cannot determine who signed a contract or whether a particular integration creates a derivative work.

For AI-assisted development, two questions deserve separate records. Does the provider permit the intended use of its output? Which elements qualify for copyright protection under applicable law? The [U.S. Copyright Office’s AI initiative](https://www.copyright.gov/ai/) provides a useful starting point for United States guidance on human authorship. Other jurisdictions may differ.

## 7. Will my customers have to release their generated applications under GPL?

**Using a GPL tool does not automatically make its output GPL.** Under [GPL v3 section 2](https://choosealicense.com/licenses/gpl-3.0/), the key question is whether the content of the output constitutes a covered work.

Return to the website-builder example. One command can generate files with very different origins.

```text
+-----------------------------+--------------------------------------------+
| Output                      | Question to ask before distribution        |
+=============================+============================================+
| A backlog generated from    | Does it reproduce any protected template   |
| the customer’s requirements | content?                                   |
+-----------------------------+--------------------------------------------+
| Newly written application   | Where did it come from, and does it        |
| code                        | incorporate covered material?              |
+-----------------------------+--------------------------------------------+
| A generated architecture    | Which diagrams, examples or text came from |
| report                      | the framework?                             |
+-----------------------------+--------------------------------------------+
| A GitHub Actions workflow   | What license applies to that template and  |
| copied from a template      | any embedded code?                         |
+-----------------------------+--------------------------------------------+
| A Python skill copied into  | Is it a copy or adaptation of the          |
| the customer’s repository   | framework runtime?                         |
+-----------------------------+--------------------------------------------+
| A container image           | What source and notice obligations apply   |
| containing the runtime      | to each included component?                |
+-----------------------------+--------------------------------------------+
```

The copied Python skill is the case I would check first. A customer selecting “proprietary” in a wizard cannot change the rights attached to code copied from somewhere else.

### A proposed template policy

I would separate reusable customer-facing templates from the implementation that runs the builder. For material I control, a permissive template license could reduce uncertainty.

```text
agentic-sdlc-skill-pack/
├── LICENSE
├── GENERATED-OUTPUTS.md
├── THIRD_PARTY_NOTICES.md
├── .agents/skills/          Framework implementation
├── templates/
│   ├── LICENSE              Proposed MIT terms for eligible templates
│   ├── applications/
│   ├── github-actions/
│   └── infrastructure/
└── examples/
    └── LICENSE              Explicit terms for eligible examples
```

A second option is a carefully drafted output exception for specified material. Either approach requires authority to license the included content. A permissive directory label cannot override third-party terms.

I would also have the generator emit a file manifest recording origin, version, license identifier and required notices for every copied asset. Before the first push, the wizard should explain any conflict between the customer’s selected license and the generated files. If a required component has unresolved rights, the developer should be able to omit it or choose a reviewed alternative.

## 8. How I would structure the commercial repositories

GitHub has a practical constraint. A normal fork of a public repository is public. For confidential work, I would create an independent private repository from a reviewed copy of the code I am authorized to use. GitHub documents [fork visibility](https://docs.github.com/en/pull-requests/reference/forks) and [repository duplication](https://docs.github.com/en/repositories/creating-and-managing-repositories/duplicating-a-repository).

A private copy changes who can access the repository. It does not change the license of material already in it.

```text
Public repositories
├── agentic-sdlc-skill-pack
├── agentic-devops
├── agentic-examples
└── agentic-documentation

Possible private repositories
├── agentic-sdlc-enterprise
├── agentic-devops-enterprise
├── agentic-management-console
├── agentic-ai-gateway
├── agentic-enterprise-connectors
└── agentic-cloud
```

I would avoid automatically merging every community change into a proprietary build. Each imported revision needs a recorded rights check. Otherwise, a routine synchronization job could bring an incompatible contribution into a commercial release.

```text
Community skills and CLI
  +--> Versioned API and tool contracts ----+
Management portal --------------------------+
Identity and tenant policies ---------------+
                                            |
                                            v
                               Enterprise orchestration
                                  |    |
                                  |    +--> AI gateway and approved providers
                                  |    +--> Audit and operational reporting
                                  v
Reviewed components and ----> Distribution approved?
licensing records                 |
                                  +-- Yes --> Hosted service
                                  |       +-> Private cloud or on-premises
                                  |       |   package
                                  |       +-> OEM distribution
                                  |
                                  +-- No ---> Resolve rights or change
                                              the package
```

REST, gRPC and MCP can make services easier to replace and test. The choice of transport alone does not establish legal independence. I would document the interfaces, the degree of coupling and the exact package delivered under each agreement.

## 9. Choosing a license version and a competitive strategy

The SPDX identifiers matter because they communicate which versions recipients can choose.

```text
+---------------------+------------------------------------------------+
| Identifier          | Recipient’s choice                             |
+=====================+================================================+
| GPL-3.0-only        | GNU GPL version 3                              |
+---------------------+------------------------------------------------+
| GPL-3.0-or-later    | Version 3 or a later GNU GPL version           |
+---------------------+------------------------------------------------+
| AGPL-3.0-only       | GNU AGPL version 3                             |
+---------------------+------------------------------------------------+
| AGPL-3.0-or-later   | Version 3 or a later GNU AGPL version          |
+---------------------+------------------------------------------------+
```

For future releases of code I control, I would consider the “only” form if I want to evaluate future license versions before adopting them. The “or later” form gives recipients flexibility. Neither choice creates exclusive commercial rights or retracts permissions granted by earlier releases. The [SPDX License List](https://spdx.org/licenses/) provides the standard identifiers.

### Can I stop another company from making money from the community edition?

No open-source license can reserve all commercial activity to the original author. The [Open Source Definition](https://opensource.org/osd) requires freedoms that include redistribution and use in commercial fields.

A competitor could offer hosting, sell support, train developers, distribute compliant copies or maintain a fork. AGPL changes certain source obligations for modified network software. It does not give me a monopoly on hosting.

If preventing competitive hosting is essential, I would evaluate a source-available or proprietary license for future code I can license that way. I would describe restrictions plainly and avoid presenting a restricted release as open source. A separate trademark policy can address misleading use of names and logos without restricting the underlying code rights.

## 10. Three strategies I would compare

```text
+--------------+-------------------+--------------------+--------------------+
| Decision     | Adoption first    | Distributed        | Hosted platform    |
|              |                   | software first     | first              |
+==============+===================+====================+====================+
| Community    | Keep LGPL v3      | Evaluate GPL v3    | Evaluate AGPL v3   |
| core         |                   |                    |                    |
+--------------+-------------------+--------------------+--------------------+
| Main         | Easier            | Stronger sharing   | Additional source  |
| advantage    | proprietary       | obligations for    | offer for modified |
|              | library           | covered            | network programs   |
|              | integration under | distributed works  |                    |
|              | specified         |                    |                    |
|              | conditions        |                    |                    |
+--------------+-------------------+--------------------+--------------------+
| Main         | Fewer integrators | Hosted             | Some customers may |
| trade-off    | may need separate | modifications may  | require additional |
|              | licensing         | remain private     | legal review       |
+--------------+-------------------+--------------------+--------------------+
| Commercial   | Management,       | Enterprise         | Hosted operations  |
| product      | integration and   | distribution and   | and enterprise     |
|              | support           | OEM rights         | service agreements |
+--------------+-------------------+--------------------+--------------------+
| Templates    | Review for        | Same review        | Same review        |
| and SDKs     | permissive        |                    |                    |
|              | licensing         |                    |                    |
+--------------+-------------------+--------------------+--------------------+
```

**My working preference is to evaluate GPL-3.0-only for the distributed tools first, while keeping the existing LGPL releases available under their original terms.** I would revisit AGPL when there is a concrete hosted product with a documented network architecture. If developers primarily embed these skills as libraries, keeping LGPL may better serve adoption.

For eligible customer templates I would consider MIT, and for independently maintained SDKs I would consider Apache-2.0. Documentation could use a separate license such as CC BY 4.0 where rights permit. I would identify exceptions explicitly, particularly third-party images, quotations and code samples.

The deciding question is what customers actually need to buy. If the answer is dependable operation, policy management and support, I can start selling those services without first changing the community license.

## 11. A practical release plan

### Phase one — Audit ownership

- [ ] Record the current license, tags and release archives for both repositories.
- [ ] Review authorship, employment agreements, contractor terms and outside contributions.
- [ ] Inventory dependencies, templates, copied scripts, examples, diagrams and AI-assisted material.
- [ ] Record which components can be distributed under each proposed license.
- [ ] Resolve unknown ownership before including a component in a proprietary release.

### Phase two — Set the rules for future contributions

- [ ] Explain the community and commercial strategy in CONTRIBUTING.md.
- [ ] Review individual and corporate contribution agreements with counsel.
- [ ] Define which generated files are intended for reuse and how notices travel with them.
- [ ] Maintain third-party notices, trademarks guidance and a licensing FAQ.
- [ ] Add CI checks for missing identifiers, incompatible components and unreviewed templates.

### Phase three — Prepare the editions

- [ ] Decide which features belong in the community product and which require a paid service.
- [ ] Build each edition from a reviewed inventory of components.
- [ ] Verify a generated customer project can be delivered under its intended terms.
- [ ] Test installation, source delivery, license notices and upgrade paths for each distribution.
- [ ] Prepare commercial agreements covering permitted uses, redistribution, support, data handling, warranties and termination.
- [ ] If a license change is approved, update license texts, source headers, package metadata, skill templates, READMEs, wiki pages and release notes together.
- [ ] Publish a migration notice identifying the first release under the new terms and explaining the status of previous releases.

## 12. The questions I would answer for a customer

**Can we use the community edition in a commercial business?**

Yes. Commercial use is allowed. Distribution, integration and network deployment can create additional obligations.

**Must we publish every application generated by the CLI?**

No automatic requirement applies to every output. Check which files contain covered code, templates or third-party assets.

**Can we buy a license to embed the runtime in a closed-source appliance?**

That is a possible commercial offering. The agreement must cover the exact runtime and versions involved, with separate treatment for third-party components.

**Can the maintainer make an earlier open-source release proprietary after we adopt it?**

The maintainer can offer different terms for future work it controls. Compliant users retain the permissions already granted for earlier copies.

**Does paying for support remove our GPL obligations?**

No. A support contract and an alternative software license are different purchases. The agreement must explicitly grant any additional rights the customer needs.

## What I would do first

I would start with a clean export from the website-builder wizard. For each generated file, I would ask where it came from, what permission allows the customer to distribute it and which notices must accompany it.

That exercise gives me a concrete answer for the developer who wants to ship a private application. It also reveals which parts of my own enterprise edition I can confidently license. I would complete that review before changing a single license header.

## References and further reading

- [GNU GPL v3](https://choosealicense.com/licenses/gpl-3.0/), especially sections 2, 5–8, 10 and 14.
- [GNU LGPL v3](https://choosealicense.com/licenses/lgpl-3.0/), especially sections 3 and 4 on application code and combined works.
- [GNU AGPL v3](https://choosealicense.com/licenses/agpl-3.0/), especially section 13 on remote network interaction.
- [MIT License](https://choosealicense.com/licenses/mit/) and [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).
- [Open Source Initiative FAQ](https://opensource.org/faq) and [Open Source Definition](https://opensource.org/osd).
- [Developer Certificate of Origin](https://developercertificate.org/) and [Qt contribution agreement](https://www.qt.io/community/legal-contribution-agreement-qt).
- [GitHub fork documentation](https://docs.github.com/en/pull-requests/reference/forks) and [duplicating a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/duplicating-a-repository).
- [U.S. Copyright Office on artificial intelligence](https://www.copyright.gov/ai/), [SPDX](https://spdx.org/licenses/), [REUSE](https://reuse.software/) and [ScanCode Toolkit](https://github.com/aboutcode-org/scancode-toolkit).

#OpenSource #SoftwareLicensing #GPL #AgenticAI #SoftwareArchitecture
