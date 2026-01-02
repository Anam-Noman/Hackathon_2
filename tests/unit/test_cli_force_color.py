import os
from src.cli import main as cli_main


def test_parser_has_force_color_flag():
    parser = cli_main.create_parser()
    args = parser.parse_args(['--interactive', '--force-color'])
    assert args.interactive is True
    assert args.force_color is True


def test_main_sets_env_when_force_color(monkeypatch):
    # Replace run_interactive_mode so we don't enter the loop
    monkeypatch.setattr(cli_main, 'run_interactive_mode', lambda: None)

    # Ensure env var not set before
    if 'RICH_FORCE_TERMINAL' in os.environ:
        del os.environ['RICH_FORCE_TERMINAL']

    exit_code = cli_main.main(['--interactive', '--force-color'])
    assert os.environ.get('RICH_FORCE_TERMINAL') == '1'
    assert exit_code == 0

    # cleanup
    del os.environ['RICH_FORCE_TERMINAL']
