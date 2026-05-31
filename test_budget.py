from models.budget_model import save_budget
from models.budget_model import get_budget

save_budget({

    "email":"test@gmail.com",

    "budget":25000

})

print(

    get_budget(
        "test@gmail.com"
    )

)