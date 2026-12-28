import import_declare_test

import sys

from splunklib import modularinput as smi
from pd_assets_helper import stream_events, validate_input


class PD_ASSETS(smi.Script):
    def __init__(self):
        super(PD_ASSETS, self).__init__()

    def get_scheme(self):
        scheme = smi.Scheme('pd_assets')
        scheme.description = 'Assets'
        scheme.use_external_validation = True
        scheme.streaming_mode_xml = True
        scheme.use_single_instance = False

        scheme.add_argument(
            smi.Argument(
                'name',
                title='Name',
                description='Name',
                required_on_create=True
            )
        )
        scheme.add_argument(
            smi.Argument(
                'account',
                required_on_create=True,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'team_id',
                required_on_create=True,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'start_days',
                required_on_create=False,
            )
        )
        return scheme

    def validate_input(self, definition: smi.ValidationDefinition):
        return validate_input(definition)

    def stream_events(self, inputs: smi.InputDefinition, ew: smi.EventWriter):
        return stream_events(inputs, ew)


if __name__ == '__main__':
    exit_code = PD_ASSETS().run(sys.argv)
    sys.exit(exit_code)