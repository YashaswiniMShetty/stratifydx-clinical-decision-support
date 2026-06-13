def get_recommendation(risk_level):

    if risk_level == "Low Risk":
        return """
        Continue routine breast health monitoring and regular medical checkups.
        The current assessment does not indicate significant concern.
        """

    elif risk_level == "Moderate Risk":
        return """
        Some suspicious characteristics were detected.
        Additional medical evaluation and diagnostic testing are recommended.
        """

    else:
        return """
        Multiple characteristics associated with malignant tumours were identified.
        Please consult a qualified healthcare professional for further evaluation.
        """