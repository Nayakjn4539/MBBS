---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 365
---

# Immune-Complex Assocaited Vasculitis

# Immune-Complex Associated Vasculitis

### Basic Concept & Pathogenesis
Immune-complex associated vasculitis is a form of vascular inflammation driven by the deposition of circulating antigen-antibody complexes into the walls of blood vessels. This mechanism is a classic example of a **[[Type III hypersensitivity reaction]]**.

> [!warning] Diagram Alert
> Flowchart demonstrating the three phases of immune complex vasculitis: 1. Immune complex formation in blood -> 2. Deposition in vessel walls -> 3. Complement activation and neutrophil recruitment leading to fibrinoid necrosis

**Step-by-step Pathogenesis:**
1. **Formation:** Exposure to an endogenous or exogenous [[antigen]] triggers antibody production, forming circulating immune complexes.
2. **Deposition:** These complexes deposit in the vessel walls (especially small and medium-sized vessels where filtration or high pressure occurs, such as in the kidney glomeruli and joints).
3. **Activation:** The deposited complexes activate the [[complement system]], specifically generating chemotactic factors like C5a.
4. **Inflammation & Damage:** [[Leukocyte Classification#Neutrophils|Neutrophils]] are recruited and undergo degranulation. They release [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]] and [[reactive oxygen species]], causing direct endothelial injury and characteristic **fibrinoid necrosis**. Local [[thrombosis]] and downstream [[Acute Limb ischemia|ischemia]] often follow.

### Major Causes and Associated Conditions
The antigens responsible for immune-complex formation can be traced back to several distinct triggers:

*   **Infections:**
    *   Hepatitis B virus (strongly associated with [[Polyarteritis Nodosa]])
    *   [[Hepatitis C|Hepatitis C virus]] (associated with [[Cryoglobulinemia]])
    *   Bacterial infections (e.g., Streptococci, Staphylococci)
*   **[[Autoimmune Diseases]]:**
    *   [[Systemic Lupus Erythematosus]] (SLE)
    *   [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] (RA)
*   **Drugs (Drug-induced hypersensitivity):**
    *   [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]], [[Sulfonamides]], NSAIDs
*   **Other Immunologic Events:**
    *   Serum sickness 
    *   [[Henoch-Schönlein purpura]] (driven by IgA immune complexes)

> **Mnemonic for Causes of Immune Complex Vasculitis:**
> Remember **"CHIDS"**
> **C**ryoglobulinemia (HCV-associated)
> **H**enoch-Schönlein Purpura / **H**epatitis B & C
> **I**nfections (Bacteria, Viruses)
> **D**rugs (Penicillin, Sulfonamides)
> **S**ystemic Autoimmune Diseases (SLE, RA) / **S**erum Sickness

### Key Disease Entities

#### 1. Polyarteritis Nodosa (PAN)
*   **Vessels Affected:** Small and medium-sized muscular arteries.
*   **Key Feature:** Characteristically spares the [[pulmonary circulation]]. 
*   **Pathology:** Segmental transmural necrotizing inflammation with superimposed aneurysms or thrombosis. Shows varying stages of lesions concurrently (acute fibrinoid necrosis mixed with healing fibrosis).
*   **Association:** About 30% of patients have circulating [[Viral Hepatitis B and C\|Hepatitis B surface antigen]] (HBsAg)-anti-HBsAg immune complexes.

#### 2. Henoch-Schönlein Purpura (HSP)
*   **Vessels Affected:** Small vessels (capillaries, venules, arterioles).
*   **Pathology:** Characterized by deposition of IgA immune complexes.
*   **Clinical Presentation:** A classic triad of palpable purpura (typically on buttocks and lower extremities), polyarthritis, and [[Chronic abdominal pain|abdominal pain]] (sometimes with [[glomerulonephritis]]). Mostly seen in children following an upper respiratory infection.

#### 3. [[Leukocytoclastic Vasculitis]] (Hypersensitivity Vasculitis)
*   **Vessels Affected:** Predominantly involves the post-capillary venules in the skin.
*   **Pathology:** Exudation of neutrophils, which undergo fragmentation and cell death (forming nuclear dust or leukocytoclasia). Associated with prominent fibrinoid necrosis.
*   **Presentation:** Typically presents as palpable purpura confined to the skin, often as a reaction to a drug or infection.

### Morphological Hallmarks

| Feature | Description |
| :--- | :--- |
| **Gross Appearance** | Petechiae, palpable purpura, mucosal ulcerations, or parenchymal infarcts supplied by the affected vessels. |
| **Microscopic Hallmark** | **Fibrinoid necrosis**: The vessel wall appears brightly eosinophilic and smudged (amorphous pink material). |
| **Cellular Infiltrate** | Abundant neutrophils infiltrating the vessel wall. |
| **Leukocytoclasia** | Debris of fragmented neutrophil nuclei (nuclear dust) scattered around the vessels, highly characteristic of small vessel immune-complex vasculitis. |
| **Vascular Lumen** | Often shows thrombotic occlusion due to endothelial damage, leading to downstream tissue ischemia. |

### Diagnostic Evaluation
*   **Tissue Biopsy:** Confirms the presence of fibrinoid necrosis and inflammatory infiltrates.
*   **[[Immunofluorescence]] (IF):** Demonstrates granular deposits of [[immunoglobulins]] (e.g., IgG, IgM, or IgA) and complement proteins (e.g., C3) in the vessel walls, confirming the immune-complex etiology. This helps differentiate it from pauci-immune (ANCA-associated) vasculitis, which lacks these deposits.
*   **Serology:** Testing for [[Hepatitis B]], Hepatitis C, Antinuclear antibodies (ANA for SLE), and Rheumatoid factor to identify the underlying trigger.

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
