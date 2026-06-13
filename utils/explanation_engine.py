# utils/explanation_engine.py

def generate_explanation(prediction, probability):
    """
    Create patient-friendly explanation.
    """

    if prediction == "Malignant":

        if probability > 90:
            return (
                "The sample exhibits several characteristics commonly "
                "associated with malignant breast tumours. "
                "The model is highly confident in this assessment."
            )

        return (
            "The sample contains patterns that are frequently observed "
            "in malignant tumours. Further clinical evaluation is recommended."
        )

    return (
        "The analysed sample appears similar to patterns commonly "
        "found in benign breast tissue. Regular medical follow-up is still advised."
    )