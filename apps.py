from django.apps import AppConfig


class GradingSystemConfig(AppConfig):
    name = 'grading_system'
    def ready(self):
        import grading_system.signals
