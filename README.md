This app does the following:
-LLM-powered flight booking agent
-Uses tool calling + schema validation
-Handles incomplete user input interactively

## Final flow:

User input
↓
LLM (tool call)
↓
Extract args
↓
Pydantic validation ← production-grade
↓
Merge memory
↓
Missing fields check
↓
Ask user OR finish

Note to self:
"\*\*data converts dictionary into function arguments"
Example:
dict: data = {
"from\_": "Delhi",
"to": "Chennai",
"passengers": 2
}
function arguemt(
from\_="Delhi",
to="Chennai",
passengers=2
)

clean_data = validated.model_dump(exclude_none=True) ----This line is very improtant to extract clean data.

if we have validated.from* # "Delhi" in python,
modeul\*dump will give {
"from\_": "Delhi",
"to":None,
"date": None,
"passengers": None
}
By adding exclude*none=True, we get
{
"from\*": "Delhi"
}
