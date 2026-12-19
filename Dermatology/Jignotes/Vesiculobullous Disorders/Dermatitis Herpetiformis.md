---
status: pending
tags: []
subject: Dermatology
topic: Vesiculobullous Disorders
up: 42
---

# Dermatitis Herpetiformis

### Dermatitis Herpetiformis (Duhring’s Disease)

Dermatitis Herpetiformis is a chronic, severely pruritic, relapsing immunobullous disease characterized by a subepidermal split. It is considered the cutaneous manifestation of gluten-sensitive enteropathy (celiac sprue). 

#### Etiology and Pathogenesis
*   **Target Antigen:** The primary autoantibody is [[IgA]] directed against epidermal transglutaminase 3. 
*   **Genetic Association:** Strongly linked to HLA-DQ2 and HLA-DQ8, as well as HLA-B8 and HLA-DRW3.
*   **Systemic Association:** Almost all patients have an associated gluten-sensitive enteropathy, although it is rarely symptomatic.
*   **Precipitating Factors:** Ingestion of a gluten-containing diet is the primary trigger. Other precipitants include [[iodine]], thyroid dysfunction, and thyroid replacement therapy.

#### Clinical Features
*   **Age of Onset:** Most commonly manifests in the 3rd decade of life.
*   **Morphology:** 
    *   Patients develop intensely pruritic, grouped erythematous papules and vesicles (3 to 6 mm in size).
    *   Because the lesions are intensely itchy, intact blisters are rarely seen; instead, excoriated lesions and crusts are the most frequent presentation.
    *   Vesicles classically arise over a brick-red base and display a **"cluster of jewels"** or **"string of pearls"** arrangement.
*   **Distribution:** Highly symmetrical. Strongly favors extensor surfaces (elbows, knees, proximal forearms), pressure points, buttocks, sacrum, and the perioral and perineal regions.
*   **Mucosal Involvement:** Mucous membranes are typically spared.

> [!warning] Diagram Alert
> Illustration of the classic symmetrical distribution of Dermatitis Herpetiformis highlighting extensor surfaces, elbows, knees, buttocks, and sacral region

#### Diagnosis and Investigations
The diagnosis relies heavily on clinical suspicion combined with classic histopathological and immunofluorescence findings. 

| Investigation | Key Findings |
| :--- | :--- |
| **[[Tzanck Smear]]** | Reveals abundant [[Leukocyte Classification#Neutrophils\|neutrophils]]; no acantholytic cells are seen. |
| **Histopathology (HPE)** | Shows a subepidermal bulla/split. Accumulation of neutrophils at the tips of the dermal papillae forms characteristic **papillary tip microabscesses**. The dermal papilla appears necrotic due to [[Coagulation Cascade)\|fibrin]] deposition. Early blisters are multilocular but become unilocular as rete ridges lose their dermal attachment. |
| **Direct Immunofluorescence (DIF)** | **Diagnostic gold standard:** Reveals granular deposits of IgA at the tips of the dermal papillae / dermoepidermal junction in *uninvolved* (perilesional) skin. The pivotal complement component C3 is also frequently demonstrable at the same site. |
| **Indirect Immunofluorescence (IIF)** | Usually negative. Circulating IgA anti-basement membrane zone antibodies are demonstrable in only about 2% of cases. |
| **Immunoelectron Microscopy** | Localizes the granular IgA deposits beneath the lamina densa, specifically in the area of the anchoring fibrils. |

> [!warning] Diagram Alert
> Histopathology of Dermatitis Herpetiformis showing a subepidermal split with papillary tip microabscesses packed with neutrophils

#### Treatment and Management
Management involves a two-pronged approach: rapid symptomatic relief with systemic medication and long-term control through dietary modification.

1.  **Pharmacological Therapy:**
    *   **[[Dapsone]]** is the drug of choice (DOC). It works dramatically and rapidly (often within days) by inhibiting neutrophil chemotaxis. 
    *   It is used alone or in combination with [[Topical and Systemic Corticosteroids|corticosteroids]]. Maintenance therapy is generally required.
    *   *Alternative options:* Sulfapyridine and [[erythromycin]] have also been tried in mild-to-moderate disease if Dapsone is contraindicated.
2.  **Dietary Modification:**
    *   A strict, lifelong **gluten-free diet** is mandatory. 
    *   While the diet works slowly to resolve skin lesions, it treats the underlying enteropathy and eventually allows the patient to reduce or completely discontinue the dose of Dapsone.

> **Mnemonic for Gluten-Free Diet:**
> Avoid the **BROW** grains to clear the skin:
> **B** - Barley
> **R** - Rye
> **O** - Oats
> **W** - Wheat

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
