from tools.file_reader import read_file

class ContextBuilder:

    def build_context(self, file_path):
        return read_file(file_path)