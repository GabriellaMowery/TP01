# services/commentary.py


# NOTES:
# This file is responsible for turning numerical forecast results
# into simple human-readable descriptions.
#
# In the app architecture, this belongs in the services layer because
# it performs a core backend job: translating technical output into plain language.
#
# More specifically:
# - forecasting.py produces numbers like slope and intercept
# - intervals.py produces uncertainty values
# - commentary.py turns those numbers into readable labels and explanations
#
# This file is called by forecast_routes.py when building the summary
# section of the final response.


def describe_trend(slope: float) -> str:
    """
    NOTES:
    This function looks at the slope value from the trend line
    and turns it into a plain-English trend label.

    Input:
    - slope: the slope of the fitted line

    Output:
    - a string label:
      "upward", "downward", or "flat"

    How it works:
    - if the slope is positive enough, the trend is upward
    - if the slope is negative enough, the trend is downward
    - if the slope is very close to zero, the trend is flat

    Why this matters:
    - a raw slope number is harder for users to interpret
    - a label makes the result easier to understand quickly

    Note:
    - the threshold values here are simple rules for this school project
    - they can be adjusted later if needed
    """

    if slope > 0.1:
        return "upward"
    elif slope < -0.1:
        return "downward"
    else:
        return "flat"