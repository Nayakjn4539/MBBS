---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 200
---

# Human herpesvirus - 8

# Human Herpesvirus 8 (HHV-8)

### Classification and Structure
Human herpesvirus 8 (HHV-8), also commonly referred to as Kaposi's sarcoma-associated herpesvirus (KSHV), is an oncogenic DNA virus. 

| Feature | Description |
| :--- | :--- |
| **Family** | [[Herpesviridae]] |
| **Subfamily** | Gammaherpesvirinae (Gamma) |
| **Genus** | Rhadinovirus |
| **Genome** | Linear, double-stranded DNA (dsDNA) |
| **Morphology** | Icosahedral nucleocapsid surrounded by a lipid envelope |
| **Target Cells** | Primarily infects [[B lymphocytes]] (B cells) |

### Pathogenesis and Mechanism of Oncogenesis
HHV-8 is a well-established oncogenic virus that establishes a latent infection in the host and plays a critical role in cellular transformation and tumor induction.

*   **Target Tissue:** The virus specifically targets and infects [[B cells]].
*   **Viral Oncogenes:** The HHV-8 genome possesses several [[oncogenes]] that actively regulate host cell functions, particularly cell proliferation and apoptosis.
*   **Lytic Gene Expression:** The mechanism of oncogenesis is largely driven by the expression of early lytic genes of HHV-8, including:
    *   Viral G protein-coupled receptor K1
    *   Viral interleukin-6 (vIL-6)
    *   K15 protein
*   **Angiogenesis and Cellular Transformation:** These viral genes induce the infected host cells to secrete a cascade of angiogenic, inflammatory, and proliferative factors. Key factors released include:
    *   Vascular endothelial growth factor (VEGF)
    *   Platelet-derived growth factor-B
    *   Angiopoietin 2
    *   Interleukin-6 (IL-6)
    *   Interleukin-8 (IL-8)
*   **Result:** The localized release of these factors leads to massive [[angiogenesis]], continuous cellular growth, and ultimately, malignant transformation of the cells.

> [!warning] Diagram Alert
> flowchart illustrating the pathogenesis of hhv-8 showing infection of b cells leading to the expression of viral early lytic genes and the subsequent release of angiogenic factors resulting in cellular transformation and kaposis sarcoma

### Clinical Manifestations
In immunocompetent hosts, HHV-8 usually produces mild symptoms such as isolated fever and rash. However, in immunocompromised individuals (especially patients with [[Acquired Immunodeficiency Syndrome]]), it is associated with specific malignancies.

| Disease | Clinical Features |
| :--- | :--- |
| **[[Vascular Anomalies\|Kaposi's sarcoma]] (KS)** | The most characteristic neoplasm associated with HHV-8 and [[HIV  AIDS\|HIV infection]]. Presents as vascular tumors involving the skin, mucous membranes, and deep viscera. The viral genome is detected in >90% of KS patients. |
| **Primary effusion lymphoma (PEL)** | A rare type of B-cell lymphoma presenting as malignant effusions in body cavities (pleural, peritoneal, or pericardial spaces) without a solid tumor mass. Also known as body-cavity-based lymphoma. |
| **Castleman's disease** | Specifically the multicentric form. It is a lymphoproliferative disorder of B cells characterized by massive lymphadenopathy and systemic inflammatory symptoms. |

***Mnemonic to remember HHV-8 associated diseases:***
**"KFC"**
*   **K** - **K**aposi's Sarcoma
*   **F** - E**f**fusion Lymphoma (Primary)
*   **C** - **C**astleman's Disease

### Laboratory Diagnosis
Because the virus is difficult to isolate in routine cell cultures, diagnostic efforts rely on molecular and serological techniques.

1.  **Molecular Methods (Gold Standard):**
    *   [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) detecting HHV-8 specific viral DNA is the most confirmatory and sensitive assay.
2.  **Serology (Antibody Detection):**
    *   Assays are available to detect antibodies against the virus, although cross-reactivity can sometimes be an issue. Formats include:
        *   Indirect immunofluorescence (Indirect-IF)
        *   Western blot
        *   [[Enzyme-linked immunosorbent assay]] (ELISA)

### Treatment and Prevention
Specific management of HHV-8 relies on antiviral therapy and reconstitution of the host's immune system.

*   **Antiviral Agents:** HHV-8 infections respond well to DNA polymerase inhibitors. Effective drugs include:
    *   [[Foscarnet]]
    *   [[Valganciclovir|Ganciclovir]]
    *   [[Cidofovir]]
*   **Immune Reconstitution:** In patients with [[HIV  AIDS|HIV]], the administration of effective [[Ritonavir|Highly active antiretroviral therapy]] (HAART) / Antiretroviral therapy (ART) reconstitutes the CD4 T-cell count and dramatically reduces the risk of developing Kaposi's sarcoma.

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
