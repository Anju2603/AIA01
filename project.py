def residue_recycling_advisor(residue_type, soil_type, farm_size_acres):
    advice = ""

    if residue_type.lower() == "wheat puralis":
        if soil_type.lower() in ["loamy", "clay"]:
            if farm_size_acres < 5:
                advice = "Recommend mulching along with composting to improve soil quality."
            else:
                advice = "Recommend mechanical incorporation of residue to enhance decomposition."
        else:
            advice = "Recommend biochar preparation from residue to improve poor soil."
   
    elif residue_type.lower() == "rice straw":
        if soil_type.lower() == "clay":
            advice = "Recommend composting and avoid burning to reduce pollution."
        else:
            if farm_size_acres < 3:
                advice = "Use residue for mulching to conserve moisture."
            else:
                advice = "Consider selling residue to bioenergy plants if available."
  
    elif residue_type.lower() == "maize stalk":
        advice = "Recommend shredding residue and composting for nutrient recycling."
    
    else:
        advice = "General recommendation: Avoid burning. Opt for composting or mulching."
    
    return advice

print("Smart Crop Residue Recycling Advisor")

residue = input("Enter residue type (e.g., wheat puralis, rice straw, maize stalk): ")
soil = input("Enter soil type (e.g., loamy, clay, sandy): ")
farm_size = float(input("Enter farm size in acres: "))

recommendation = residue_recycling_advisor(residue, soil, farm_size)
print("Recommended residue management advice:")
print(recommendation)