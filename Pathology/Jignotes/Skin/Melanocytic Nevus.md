---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 908
---

# Melanocytic Nevus

A `Melanocytic Nevus (commonly referred to as a pigmented mole) is a very common benign neoplasm derived from `melanocytes. While most lesions are strictly benign and pose only a cosmetic problem, evaluating them properly is critical as certain variants carry a risk of progressing to [[malignant melanoma]].

#### Histological Variants of Melanocytic Nevi

Based on the architectural location and microscopic features of the `nevus cells, these lesions are classified into the following important histological variants:

1. **Lentigo**: This represents the replacement of the `basal layer of the [[epidermis]] by proliferating `melanocytes`.
2. **Junctional Nevus**: The `nevus cells` are strictly located at the epidermal-dermal junction. These cells typically form well-circumscribed `nests.
3. **Compound Nevus**: This is the most common type of `pigmented nevus. It is characterized by `junctional activity (nests at the epidermal-dermal junction) combined with clusters of benign nevus cells dropping down into the `dermis to a variable depth. These cells frequently contain coarse, granular, brown-black `melanin pigment.
4. **Intradermal Nevus**: This variant exhibits slight or completely absent `junctional activity`. The lesion is predominantly situated in the `upper dermis as cords and nests of uniform `nevus cells`. The `melanin pigment`within these cells is coarse and irregular, andmultinucleate nevus cells are commonly seen.
5. **Spindle Cell Nevus (Juvenile Melanoma)**: A specific type of compound nevus demonstrating `junctional activity` where the cells appear elongated and epithelioid. [[Melanin]] may or may not be present. _Clinical Importance:_ It is frequently confused with `malignant melanoma` upon histological examination, despite its benign nature.
6. **Blue Nevus**: Histologically distinct as it is composed of highly dendritic spindle nevus cells heavily pigmented with melanin, rather than the usual rounded or cuboidal cells.
7. **Dysplastic Nevus**: These are atypical nevi that carry a significantly increased risk of progression to `malignant melanoma`. They present as flat macules or slightly elevated plaques with irregular borders and variable pigmentation, and are larger than typical acquired nevi. They are often multiple, and many cases are familial and inheritable. Microscopically, they show melanocytic proliferation at the epidermo-dermal junction accompanied by `cytologic atypia.

> [!warning] Diagram Alert
> Histological cross-section of skin showing the location of nevus cells in Junctional, Compound, and Intradermal nevi to visually demonstrate the migration of melanocytes from the epidermis down into the dermis

#### Distinguishing Benign Nevi from Malignant Melanoma

It is crucial to distinguish a simple benign mole from a `malignant melanoma` both clinically and microscopically.

| Feature                 | `Benign Mole`                                                                             | `Malignant Melanoma`                                                                                       |
| :---------------------- | :---------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------- |
| **Symmetry**            | Symmetrical                                                                               | Asymmetrical                                                                                               |
| **Border**              | Well-demarcated                                                                           | Border irregularity                                                                                        |
| **Colour**              | Uniformly pigmented                                                                       | Colour change (variegated pigmentation)                                                                    |
| **Diameter**            | Small, less than 6 mm                                                                     | Diameter more than 6 mm                                                                                    |
| **Common Locations**    | Skin of face, mucosa                                                                      | Skin, mucosa of nose, bowel, anal region                                                                   |
| **Histopathology**      | Nests of uniform cells; irregular, coarse clumps of `melanin`; inflammation may be absent | Malignant cells with atypia, mitoses, and nucleoli; fine `melanin granules; inflammation often present |
| **Biological Behavior** | Remains confined; poses a cosmetic problem only                                           | Early hematogenous and/or lymphatic spread                                                                 |

_Data derived from the Distinguishing Features of Benign Mole and Malignant Melanoma._

#### Mnemonic for Clinical Evaluation

To easily remember the warning signs that suggest a `Melanocytic Nevus` might be transforming into a `malignant melanoma`, dermatologists utilize the **ABCD** criteria:

- **A** - **A**symmetry
- **B** - **B**order irregularity
- **C** - **C**olour change
- **D** - **D**iameter greater than 6 mm

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
