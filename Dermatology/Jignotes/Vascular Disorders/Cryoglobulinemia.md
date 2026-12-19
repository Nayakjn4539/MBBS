---
status: pending
tags: []
subject: Dermatology
topic: Vascular Disorders
up: 166
---

# Cryoglobulinemia

Cryoglobulinemia is a vascular disorder characterized by the presence of abnormal circulating [[Protein|proteins]] (cryoglobulins) that precipitate when exposed to cold temperatures and dissolve when rewarmed. The condition primarily presents with cutaneous and systemic manifestations secondary to [[thrombosis]] or immune-mediated [[vasculitis]]. 

> [!warning] Diagram Alert
> Flowchart detailing the classification of Cryoglobulinemia into Type I and Mixed (Type II & III), including their respective associated underlying diseases and primary pathophysiologic mechanisms (thrombotic vs. inflammatory)

#### Pathogenesis and Classification
The disorder is broadly classified into two major categories based on the composition of the cryoproteins and their underlying triggers:

*   **Type I Cryoglobulinemia**: Results from a primary thrombotic process linked to a myeloproliferative disorder or clonal plasma cell expansion. The vascular occlusion leads to a non-inflammatory vasculopathy with secondary inflammation occurring only as the body attempts to reestablish circulation. 
*   **Mixed Cryoglobulinemia**: Often associated with [[Hepatitis C|Hepatitis C virus]] (HCV) infection or underlying connective tissue disease. This form predominantly causes an inflammatory vasculitis driven by immune-complex deposition in the vessel walls.

#### Clinical Features
The clinical presentation depends largely on the type of cryoglobulinemia and the size of the vessels affected. 

**Cutaneous Manifestations**
*   **Type I (Thrombotic)**: Tends to present with fixed livedo (livedo racemosa), retiform purpura, and cutaneous ulcerations due to vessel occlusion. 
*   **Mixed (Inflammatory)**: Presents most classically with palpable purpura secondary to small-vessel inflammation, but can also cause [[livedo reticularis]], petechiae, and [[Hemorrhagic Disorders|ecchymoses]].

**Systemic Manifestations**
Patients frequently develop multi-organ involvement:
*   **Neurologic**: Neuropathy and other neurologic complications occur in 40% of patients.
*   **Musculoskeletal**: Arthralgias are a frequent complaint.
*   **Renal**: Renal disease develops in approximately 25% of patients. 
*   **Glandular**: [[Xerostomia]] and [[xerophthalmia]] are commonly seen.
*   **Vascular**: Widespread systemic vasculitis occurs in about 10% of patients.

#### Diagnosis and Laboratory Evaluation
Diagnostic confirmation requires a correlation of clinical findings with laboratory evidence of cryoglobulins and tissue biopsy.

*   **Serology & Blood Tests**: 
    *   **Cryoglobulins**: Detected in the serum.
    *   **Complement levels**: Hypocomplementemia is seen in 90% of cases.
    *   **Rheumatoid Factor (RF)**: Positive in 70% of patients.
    *   **ANCA**: Antineutrophil cytoplasmic antibodies (ANCAs) are rarely positive in this condition.
    *   **Viral Serologies**: Hepatitis C serology is vital given the strong association.
*   **Skin Biopsy**: Usually demonstrates [[leukocytoclastic vasculitis]] (LCV) in mixed variants. 

**Mnemonic for Mixed Cryoglobulinemia Presentation:** 
**C-R-Y-O**
*   **C**omplement low (90%)
*   **R**heumatoid Factor positive (70%)
*   **Y**es to Hepatitis C
*   **O**rgan damage (Neuropathy in 40%, Renal disease in 25%)

#### Management and Treatment
Treatment is dictated by the presence of symptoms, the underlying etiology, and disease severity. Asymptomatic disease requires no active treatment. For symptomatic disease, therapy aims to eliminate the underlying condition and suppress the pathological immune response.

| Disease Subtype | Underlying Cause | Preferred Treatment Modalities |
| :--- | :--- | :--- |
| **Type I Cryoglobulinemia** | Myeloproliferative disorders, Plasma cell dyscrasias | Address the underlying myeloproliferative disorder.<br>• [[Thalidomide]] has shown benefit in patients with retiform purpura and clonal plasma cell expansion. |
| **Mixed Cryoglobulinemia** | Hepatitis C virus (HCV) | Goal is reduction of HCV viral load.<br>• Interferon alfa plus [[ribavirin]] (Note: vasculitis may temporarily flare with [[Interferons\|interferon]] treatment). |
| **Mixed Cryoglobulinemia** | Connective tissue disease or Idiopathic | Suppression of immune response using:<br>• Systemic corticosteroids<br>• Colchicine or [[Dapsone]]<br>• Immunosuppressants ([[cyclophosphamide]], [[azathioprine]])<br>• Intravenous immune globulin (IVIG)<br>• [[Infliximab]] |
| **Severe/Refractory Disease** | Multi-organ involvement (Renal, Neurologic, Cardiac) | • [[Rituximab]] (anti-CD20 monoclonal antibody).<br>• Plasmapheresis.<br>• Cryofiltration apheresis (the most effective method for direct removal of cryoproteins). |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
