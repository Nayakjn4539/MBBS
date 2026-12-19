---
status: pending
tags: []
subject: Dermatology
topic: Vasculitis
up: 170
---

# Henoch-Schönlein Purpura

### Henoch-Schönlein Purpura ([[Henoch-Schönlein Purpura|IgA Vasculitis]])

**Henoch-Schönlein Purpura (HSP)**, also known as **IgA vasculitis**, is the most common type of **small vessel vasculitis** in children, though it can also affect adults. It is a variant of **hypersensitivity vasculitis** characterized by the deposition of **immune complexes** containing **[[IgA]]** in the walls of postcapillary venules.

#### Etiology and Triggers
The exact cause is often idiopathic, but it frequently occurs following a trigger that elicits an abnormal immune response. Recognized triggers include:
*   **Infections**: Most commonly follows upper respiratory tract infections (e.g., **Group A Streptococcus**, **[[Mycoplasma Pneumoniae|Mycoplasma]]**, viral infections).
*   **Other pathogens**: Association with ***[[Helicobacter pylori]]*** infection has been noted.
*   **Drugs**: Various medications can precipitate the condition.
*   **Underlying diseases**: Can occasionally be associated with **solid-organ malignancies** in adult-onset cases.

#### Clinical Features
The clinical presentation is a classic tetrad affecting the skin, joints, gastrointestinal tract, and kidneys. 

**Mnemonic for HSP Clinical Tetrad: "PAIN"**
*   **P**urpura (**palpable purpura** on lower extremities)
*   **A**rthritis / Arthralgia
*   **I**ntestinal pain (GI bleeding/melena)
*   **N**ephropathy (Hematuria/proteinuria)

*   **[[Vitamin A#Cutaneous Lesions|Cutaneous Lesions]]**: The hallmark is **palpable purpura** (non-blanching, raised, erythematous-to-violaceous lesions). They are characteristically **symmetrical** and primarily localized to the **lower extremities** and buttocks. Less frequently, they involve the upper extremities. 
*   **Gastrointestinal Involvement**: Presents as colicky abdominal pain and melena (gastrointestinal hemorrhage) due to bowel ischemia and vasculitis.
*   **Renal Involvement**: **Henoch-Schönlein nephritis** manifests as microscopic or macroscopic hematuria, proteinuria, and the presence of red blood cell (RBC) casts. It is the most significant determinant of long-term morbidity. *Note: The presence of IgM in the lesional skin of adults is an indicator of renal involvement*.
*   **Musculoskeletal Involvement**: Transient, non-destructive **[[arthritis]]** or arthralgia commonly affecting the knees and ankles.

> [!warning] Diagram Alert
> Clinical tetrad of Henoch-Schönlein Purpura showing palpable purpura symmetrically on the lower legs, joint inflammation in the knees, and call-outs indicating abdominal pain and renal involvement

#### Histopathology and Immunopathology
*   **Histopathology**: Skin biopsy reveals **[[leukocytoclastic vasculitis]]** (LCV). It is characterized by an angiocentric segmental inflammation of the **postcapillary venules**. Key features include:
    *   **Fibrin deposition** and **fibrinoid necrosis** of the vessel walls.
    *   Infiltration by **[[Leukocyte Classification#Neutrophils|neutrophils]]** demonstrating nuclear fragmentation (**karyorrhexis** or **leukocytoclasia**) and nuclear debris.
    *   **Endothelial cell swelling**.
*   **Direct Immunofluorescence** (DIF): Confirms the diagnosis. Shows prominent granular or linear **IgA deposits** (along with C3 and fibrin) within the walls of the postcapillary venules of involved skin.

#### Investigations
Diagnosis relies on clinical features confirmed by histological and laboratory evaluation to assess systemic involvement:

| Organ System / Purpose | Investigation / Finding |
| :--- | :--- |
| **Hematology** | **Platelet count**: Crucial to differentiate from thrombocytopenic purpura. In HSP, the platelet count is **normal**. |
| **Skin** | **Skin biopsy** for H&E (**leukocytoclastic vasculitis**) and **Direct Immunofluorescence** (IgA deposition). |
| **Renal** | **Urine analysis**: Look for **[[proteinuria]]**, hematuria, and **RBC casts** to rule out/confirm nephritis. |
| **Gastrointestinal** | **Stool for occult blood**: To detect intestinal involvement/bleeding. |

#### Treatment and Management
Management depends on the severity of the disease and the extent of systemic involvement.

*   **General and Mild Disease**:
    *   Identify and eliminate potential triggers (e.g., stop offending drugs, treat underlying infections).
    *   **Bed rest** and supportive care.
    *   Symptomatic treatment for joint and skin manifestations (e.g., NSAIDs for arthritis, though used with caution if renal involvement is suspected).
*   **Severe Disease with Systemic Involvement** (e.g., severe GI pain, significant **[[glomerulonephritis]]**):
    *   Aggressive treatment with **systemic corticosteroids** (e.g., **methylprednisolone**).
    *   Addition of **immunosuppressives** (such as **[[Cyclosporine|Cyclosporine A]]**) is often utilized for severe or refractory **Henoch-Schönlein nephritis**.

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
