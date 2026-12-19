---
status: pending
tags: []
subject: Pathology
topic: Acute Viral Infections
up: 261
---

# Measles

### **Measles (Rubeola)**

#### **Aetiology and Epidemiology**
*   **Causative Agent**: [[Measles virus]], which is a single-stranded RNA virus belonging to the Paramyxoviridae family.
*   **Transmission**: Highly contagious; spreads efficiently via the airborne route through aerosolized respiratory droplets.
*   **Incubation Period**: Typically 9 to 11 days.
*   **At-Risk Populations**: Occurs primarily in unvaccinated individuals, those with vaccination failure, and children in lower-income countries suffering from poor nutrition. The disease can be exceptionally severe in patients with defects in [[cellular immunity]] (e.g., those with [[HIV  AIDS|HIV]] or hematologic malignancy).

#### **Pathogenesis**
The pathogenesis of measles involves an intricate interaction between viral surface proteins and specific host cell receptors.

| Target Host Receptor | Primary Cell Types Expressing Receptor | Function / Role in Pathogenesis |
| :--- | :--- | :--- |
| **SLAMF1** (Signaling lymphocytic activation molecule family member 1) | Activated [[lymphocytes]], [[dendritic cells]], and [[monocytes]] | Acts as the initial receptor for viral infection upon entry. |
| **Nectin-4** | Basal surface of [[Simple diffusion\|epithelial cells]] | Crucial for viral replication within the respiratory tract before shedding in respiratory secretions. |
| **CD46** | All nucleated human cells | Used only by the culture-adapted virus (including the vaccine strain), not by the wild-type virus. |

1.  **Initial Infection**: The virus initially multiplies within the upper respiratory epithelial cells.
2.  **Lymphatic Spread**: From the respiratory tract, the virus spreads to local lymphoid tissues where it replicates extensively in mononuclear cells (T lymphocytes, macrophages, and dendritic cells).
3.  **Viremia and Dissemination**: Replication in lymphoid tissue leads to primary viremia, resulting in systemic dissemination to the conjunctiva, skin, respiratory tract, urinary tract, small blood vessels, and the [[central nervous system]].
4.  **Host Immune Response**: T cell-mediated immunity develops to control the viral infection; this exact immune response is responsible for producing the characteristic measles rash. 

> [!warning] Diagram Alert
> Flowchart depicting the stepwise pathogenesis and viral dissemination of Measles virus from initial respiratory infection to systemic viremia

#### **Clinical Features**
*   **Koplik spots**: A pathognomonic early mucosal rash (enanthem) presenting as small, irregular, bluish-white dots (approx. 1 mm) surrounded by erythema. These are clustered on the buccal mucosa near the opening of the Stensen ducts (opposite the maxillary 2nd molars).
*   **Cutaneous Exanthem**: A blotchy, reddish-brown maculopapular rash that typically begins on the face and spreads to the trunk and proximal extremities. 

#### **Morphology and Histopathology**
The morphological hallmarks of measles are characterized by specific changes in the skin, mucosa, and lymphoid organs:
*   **Skin**: The rash is produced by dilated skin vessels, interstitial edema, and a prominent mononuclear perivascular infiltrate.
*   **Oral Mucosa**: Histological sections of Koplik spots reveal ulcerated mucosal lesions with a strong neutrophilic exudate, tissue necrosis, and neovascularization.
*   **Lymphoid Organs**: Lymph nodes display marked follicular hyperplasia and large germinal centers.
*   **Pathognomonic Cells**: The hallmark microscopic feature is the presence of randomly distributed, characteristic multinucleate giant cells known as **Warthin-Finkeldey cells**. 
    *   These cells display glassy, eosinophilic intranuclear inclusions (Cowdry type A-like) as well as intracytoplasmic inclusions.
    *   They can be found in lymphoid organs, lung tissue, and sputum.

> [!warning] Diagram Alert
> Histopathological illustration of Warthin-Finkeldey multinucleate giant cells showing prominent eosinophilic intranuclear and intracytoplasmic inclusions

#### **Complications**
Measles can lead to severe and life-threatening complications, particularly in malnourished individuals or those with deficient cellular immunity. 

**Mnemonic to remember Measles Complications: DOPES**
*   **D**iarrhea (can lead to severe protein-losing enteropathy)
*   **O**titis media (middle-ear infection)
*   **P**neumonia (peribronchial and interstitial mononuclear cell infiltration; superimposed bacterial infections can occur)
*   **E**ncephalitis (acute)
*   **S**SPE (**subacute sclerosing panencephalitis**)

*Note on SSPE*: subacute sclerosing panencephalitis is a rare, devastating late complication associated with a replication-defective variant of the measles virus causing persistent infection, resulting in permanent brain damage. Another severe CNS complication includes measles inclusion body encephalitis seen primarily in immunosuppressed patients.

#### **Laboratory Diagnosis**
*   **Clinical Diagnosis**: Often made based on the pathognomonic presentation of Koplik spots and the typical rash.
*   **Serology**: Detection of measles-specific antibodies.
*   **Molecular Testing**: Detection of viral RNA in respiratory secretions or urinary sediments via polymerase chain reaction.
*   **Viral Culture**: Possible but rarely performed in routine clinical settings.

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
