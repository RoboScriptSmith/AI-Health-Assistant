"""Custom domain exceptions for AI-Health-Assistant."""


class HealthAssistantError(Exception):
    status_code = 400
    code = "health_assistant_error"

    def __init__(self, message: str, code: str = None, status_code: int = None):
        super().__init__(message)
        self.message = message
        if code:
            self.code = code
        if status_code:
            self.status_code = status_code


class InvalidClinicalInputError(HealthAssistantError):
    code = "invalid_clinical_input"
    status_code = 422


class ModelArtifactError(HealthAssistantError):
    code = "model_artifact_error"
    status_code = 500
