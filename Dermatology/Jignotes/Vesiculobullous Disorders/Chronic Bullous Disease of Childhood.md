---
status: pending
tags: []
subject: Dermatology
topic: Vesiculobullous Disorders
up: 43
---

# Chronic Bullous Disease of Childhood

### Chronic Bullous Disease of Childhood (Linear IgA Dermatosis)

Chronic bullous disease of childhood (CBDC) is a rare, acquired, autoimmune vesiculobullous disorder that primarily affects children. It is considered the pediatric variant of linear IgA bullous dermatosis (LABD). The disease is characterized by the spontaneous eruption of blisters and a distinct immunopathologic finding of linear [[IgA]] deposits at the dermoepidermal junction.

#### Etiology and Pathogenesis
*   **Autoantibodies:** The disease is mediated by IgA autoantibodies that target antigens within the basement membrane zone (BMZ).
*   **Target Antigens:** The most common target is a 97 kDa antigen (LABD97), which represents a cleaved extracellular domain of collagen XVII (also known as [[Bullous Pemphigoid|BP180]]) located in the lamina lucida.
*   **Genetics:** Pediatric patients often demonstrate an increased frequency of HLA-B8, HLA-DR3, and HLA-DQ2 antigens. 
*   **Associations:** Unlike [[dermatitis herpetiformis]], CBDC has an *absence* of coexisting gluten-sensitive enteropathy (celiac disease). However, it has been reported to occur in conjunction with [[Crohn's disease]]. (Note: In adults, linear IgA dermatosis is often drug-induced, classically by [[vancomycin]]).

#### Clinical Features
*   **Age of Onset:** Typically presents in the first decade of life (preschool-aged children).
*   **Lesion Morphology:**
    *   Presents as tense, clear vesicles and bullae arising on normal, erythematous, or urticarial bases.
    *   **Classic Signs:** Blisters frequently arrange in annular or polycyclic configurations. New blisters arise at the periphery of resolving older lesions, creating the pathognomonic **"cluster of jewels"** or **"string of pearls"** appearance.
*   **Distribution:** 
    *   Lesions frequently localize to the flexures, lower abdomen, pelvic region, buttocks, and lower extremities.
    *   There is a classic predilection for clustering around body orifices (perioral, perianal, and perineal areas).
*   **Mucosal Involvement:** Usually spared or infrequent in children, unlike the adult form where mucosal involvement can be severe.
*   **Symptoms:** Variable pruritus, ranging from mild to severe, accompanied by a burning sensation.

#### Investigations and Diagnosis
A definitive diagnosis requires a combination of clinical evaluation, histopathology, and immunofluorescence studies.

*   **Tzanck Smear:** Cytodiagnostic smear of blister fluid predominantly reveals [[Leukocyte Classification#Neutrophils|neutrophils]], differentiating it from bullous pemphigoid which predominantly shows [[Neutrophil Structure and Function|eosinophils]].
*   **Histopathology:**
    *   Demonstrates a subepidermal split/bulla.
    *   Accumulation of neutrophils at the tips of the dermal papillae forming microabscesses (very similar to dermatitis herpetiformis).
    *   Leukocytoclasis and [[Coagulation Cascade)|fibrin]] are present at the papillary tips.
    *   Eosinophils are typically scant or completely absent along the basement membrane.
    > [!warning] Diagram Alert
> Histopathology of Chronic Bullous Disease of Childhood showing a subepidermal blister with neutrophilic microabscesses at the dermal papillary tips
*   **Immunofluorescence:**
    *   **Direct immunofluorescence (DIF):** The gold standard for diagnosis. Shows continuous, linear deposits of IgA at the lamina lucida of the basement membrane zone in perilesional normal skin.
    *   **Indirect immunofluorescence (IIF):** Circulating IgA anti-BMZ antibodies may be detected in the serum in low titers, but this is less consistently positive than DIF.

#### Differential Diagnosis
CBDC must be carefully differentiated from other subepidermal blistering disorders:

| Feature | Chronic Bullous Disease of Childhood | Dermatitis Herpetiformis | Bullous Pemphigoid |
| :--- | :--- | :--- | :--- |
| **Primary Age** | 1st decade of life | 3rd to 4th decade | 6th to 8th decade |
| **Morphology** | Tense bullae ("string of pearls") | Grouped papulovesicles | Large tense bullae |
| **Distribution** | Lower trunk, flexures, periorificial | Extensor surfaces (elbows, knees), buttocks | Lower abdomen, flexures, trunk |
| **DIF Pattern** | Linear IgA at DEJ | Granular IgA at dermal papillary tips | Linear [[IgG]] and C3 at DEJ |
| **Associated Disease** | Crohn's disease | Gluten-sensitive enteropathy | Neurological disorders |
| **Predominant Cell** | Neutrophils | Neutrophils | Eosinophils |

#### Treatment and Management
*   **First-Line Therapy:** 
    *   **[[Dapsone]]:** Highly effective. It acts by inhibiting neutrophil chemotaxis and preventing tissue damage. 
    *   **Sulfapyridine:** Frequently used as an alternative or is considered superior to Dapsone in some protocols, especially if Dapsone induces adverse hematological effects (e.g., hemolytic anemia, [[methemoglobinemia]]).
*   **Refractory Cases:** 
    *   A short course of systemic [[Topical and Systemic Corticosteroids|corticosteroids]] (e.g., [[prednisolone]]) may be required to quickly control acute flare-ups. This is typically used in combination with Dapsone or Sulfapyridine.
*   **Diet:** Unlike Dermatitis Herpetiformis, a gluten-free diet offers no therapeutic benefit in CBDC and is not indicated.

> **Mnemonic for CBDC / Linear IgA:**
> **C**hildren
> **B**ullae (form a **B**eautiful "String of pearls")
> **D**apsone is the drug of choice
> **C**ontinuous linear IgA on DIF / **C**rohn's disease association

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
