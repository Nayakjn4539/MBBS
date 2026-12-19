---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 697
---

# Henoch-Schönlein Purpura

### Henoch-Schönlein Purpura (Renal Manifestations)

#### Pathogenesis and Aetiology
*   **Classification**: Henoch-Schönlein Purpura (HSP) is a systemic, small vessel vasculitis.
*   **Mechanism**: It is a classic immune complex mediated disease driven by a circulating [[Type III hypersensitivity reaction]].
*   **Underlying Defect**: The disease is characterized by the deposition of aberrant IgA immune complexes in the walls of small vessels (arterioles, capillaries, venules) throughout the body, and specifically within the glomerular mesangium of the kidney.
*   **Relationship to Primary Glomerular Disease**: The renal lesions of HSP are morphologically and pathomechanistically identical to [[IgA nephropathy]] (Berger disease). HSP essentially represents the systemic, systemic-vasculitic form of this glomerular disease.

#### Clinical Features
*   **Cutaneous Presentation**: Palpable, non-thrombocytopenic purpura characteristically distributed over the extensor surfaces of the lower extremities and buttocks.
*   **Systemic Presentation**: Patients frequently present with migratory polyarthralgia, colicky [[Chronic abdominal pain|abdominal pain]], and gastrointestinal bleeding.
*   **Renal Presentation**: Manifests clinically as gross or microscopic [[haematuria]], [[proteinuria]], or a full-blown [[nephritic syndrome]]. 

*Mnemonic for Type III Hypersensitivity Reactions*:
**SHARP**
*   **S**erum sickness / SLE (visceral lesions)
*   **H**enoch-Schönlein Purpura
*   **A**rthus reaction
*   **R**eactive arthritis
*   **P**ost-streptococcal Glomerulonephritis

*Mnemonic for HSP Clinical Triad*:
**HSP**
*   **H**ematuria (Renal involvement)
*   **S**pots (Purpuric skin rash)
*   **P**ain (Abdominal colics & Polyarthralgia)

#### Renal Pathology (HSP Nephritis)
> [!warning] Diagram Alert
> Microscopic appearance and immunofluorescence of a glomerulus in Henoch-Schönlein Purpura showing mesangial expansion and granular IgA deposition

| Evaluation Modality | Characteristic Findings |
| :--- | :--- |
| **Light Microscopy (LM)** | Highly variable. Ranges from mild mesangial proliferation (mesangioproliferative glomerulonephritis) to focal proliferative glomerulonephritis. In severe cases, extensive epithelial crescent formation occurs in the Bowman space, leading to rapidly progressive glomerulonephritis (RPGN). |
| **Electron Microscopy (EM)** | Characteristic electron-dense deposits located primarily within the mesangium. Occasional subendothelial deposits may be observed in cases with severe active disease. |
| **Immunofluorescence Microscopy (IF)** | The definitive diagnostic hallmark is the diffuse, granular deposition of [[IgA]] and complement C3 localized strictly to the mesangial regions of the glomerular tuft. |

#### Diagnosis and Investigations
*   **Urine Analysis**: Microscopic examination reveals dysmorphic red blood cells and RBC casts (indicative of active [[glomerulonephritis]]), along with variable degrees of proteinuria.
*   **Haematology**: Normal platelet count and normal coagulation profile. This is a critical step to differentiate HSP from thrombocytopenic purpura (like ITP or TTP) and disseminated intravascular coagulation (DIC).
*   **Renal Biopsy**: Not always necessary if the clinical picture is classic, but highly indicated in severe renal impairment to assess the proportion of glomeruli with crescents, which directly dictates the patient's long-term prognosis.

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
