import json
import configparser

class ConfigParser:
    def __init__(self, file_path, file_type):
        self.file_path = file_path
        self.file_type = file_type

    def parse_ini(self):
        config = configparser.ConfigParser()
        config.read(self.file_path)
        return config

    def parse_json(self):
        with open(self.file_path, 'r') as f:
            return json.load(f)

    def get_config(self):
        if self.file_type == 'ini':
            return self.parse_ini()
        elif self.file_type == 'json':
            return self.parse_json()
        else:
            raise ValueError('Invalid file type')

class ConfigWriter:
    def __init__(self, file_path, file_type):
        self.file_path = file_path
        self.file_type = file_type

    def write_ini(self, config):
        with open(self.file_path, 'w') as f:
            config.write(f)

    def write_json(self, config):
        with open(self.file_path, 'w') as f:
            json.dump(config, f)

    def write_config(self, config):
        if self.file_type == 'ini':
            self.write_ini(config)
        elif self.file_type == 'json':
            self.write_json(config)
        else:
            raise ValueError('Invalid file type')

parser = ConfigParser('config.ini', 'ini')
config = parser.get_config()
print(config)

writer = ConfigWriter('config.json', 'json')
writer.write_config({'key': 'value'})