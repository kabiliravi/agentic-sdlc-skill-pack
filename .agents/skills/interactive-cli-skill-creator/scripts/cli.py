from create import wizard


if __name__ == '__main__':
    try:
        wizard()
    except (KeyboardInterrupt, EOFError):
        print('Stopped.')
