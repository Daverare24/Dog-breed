# Dog Breed Categorization Program

def categorize_dog_breed(breed):
    breed = breed.lower()

    # Define breed categories
    working_dogs = ["boxer", "rottweiler", "doberman", "great dane", "siberian husky", "saint bernard"]
    sporting_dogs = ["labrador retriever", "golden retriever", "cocker spaniel", "irish setter", "pointer"]
    toy_dogs = ["chihuahua", "pomeranian", "shih tzu", "maltese", "yorkshire terrier", "pug"]
    hounds = ["beagle", "bloodhound", "greyhound", "basset hound", "dachshund"]
    terriers = ["bull terrier", "fox terrier", "scottish terrier", "west highland terrier"]
    non_sporting_dogs = ["bulldog", "dalmatian", "poodle", "boston terrier", "lhasa apso"]

    # Determine category
    if breed in working_dogs:
        category = "Working Dog"
    elif breed in sporting_dogs:
        category = "Sporting Dog"
    elif breed in toy_dogs:
        category = "Toy Dog"
    elif breed in hounds:
        category = "Hound"
    elif breed in terriers:
        category = "Terrier"
    elif breed in non_sporting_dogs:
        category = "Non-Sporting Dog"
    else:
        category = "Unknown Category"

    return category


# Main program
if __name__ == "__main__":
    print("🐶 Welcome to the Dog Breed Categorizer 🐾")
    breed_name = input("Enter the name of a dog breed: ").strip()
    category = categorize_dog_breed(breed_name)
    print(f"\nThe breed '{breed_name.title()}' belongs to the category: {category}")
