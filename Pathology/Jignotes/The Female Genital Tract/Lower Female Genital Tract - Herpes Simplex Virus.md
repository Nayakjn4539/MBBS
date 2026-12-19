---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 778
---

# Lower Female Genital Tract - Herpes Simplex Virus

### [[Herpes Simplex Virus]] ([[HSV Infection|HSV]]) Infection of the Lower Female Genital Tract

#### Aetiology and Transmission
*   **Causative Agent:** Genital herpes is primarily caused by Herpes Simplex Virus Type 2 (HSV-2), though Herpes Simplex Virus Type 1 (HSV-1) is increasingly implicated in lower genital tract infections.
*   **Mode of Transmission:** Direct sexual contact with infected mucosal surfaces or skin.
*   **Sites of Infection:** The virus preferentially replicates in the squamous epithelium of the [[vulva]], [[vagina]], and ectocervix, but may ascend to involve the endocervical epithelium and endometrial epithelium.

#### Pathogenesis and Life Cycle
1.  **Primary Infection:** The virus enters the host through mucosal micro-abrasions and replicates within the [[Simple diffusion|epithelial cells]], causing localized cellular destruction and triggering a localized [[Termination of Acute Inflammatory Response\|inflammatory response]].
2.  **Latency:** Viral nucleocapsids spread to the local sensory neurons innervating the primary site of infection. They are transported along axons to the neuronal cell bodies (typically the sacral ganglia for genital herpes), where the virus establishes a latent infection and evades immune recognition.
3.  **Reactivation:** Triggered by stress, immunosuppression, or hormonal changes. The virus travels back down the sensory nerves to the mucocutaneous surfaces, causing recurrent vesicular lesions and active viral shedding.

> [!warning] Diagram Alert
> Flowchart demonstrating the lifecycle of Herpes Simplex Virus from primary mucosal infection, retrograde axonal transport, latency in the sensory ganglion, and subsequent antegrade transport leading to clinical reactivation and viral shedding

#### Clinical Manifestations
*   **Primary Lesions:** Patients develop painful, clear, intraepithelial vesicles (blisters) that rapidly burst, crust over, and form shallow, red, superficial ulcerations.
*   **Associated Symptoms:** Local pain, intense itching, dysuria, and regional lymphadenopathy.
*   **Recurrent Lesions:** Generally milder and of shorter duration due to existing host immunity.

#### Histopathology and Cytopathology
The morphological hallmark of HSV infection is best observed on a Papanicolaou smear (Pap smear) or tissue biopsy. The cytopathic effects are classic and diagnostically definitive.

**Microscopic Features:**
*   **Vesicle Formation:** Intracellular edema and ballooning degeneration of epidermal cells eventually lead to the formation of characteristic intraepithelial vesicles.
*   **Nuclear Changes:** Infected cells display enlarged nuclei with a watery, "ground-glass" chromatin appearance.
*   **Inclusion Bodies:** Presence of large, pink-to-purple intranuclear inclusions called Cowdry type A inclusions. These acidophilic inclusions push the host cell chromatin to the extreme periphery of the nuclear membrane.
*   **Syncytia Formation:** Fusion of infected epithelial cells leads to the formation of multinucleated syncytial cells (or multinucleated giant cells).

| **Histopathological Feature** | **Description in HSV Infection** |
| :--- | :--- |
| **Cell Size** | Mild increase in cellular size (cellular hypertrophy) |
| **Nuclei** | Enlarged, multiple, with a watery "ground-glass" appearance |
| **Inclusions** | Prominent eosinophilic Cowdry type A inclusions |
| **Cell Arrangement** | Multinucleated giant cells demonstrating characteristic internuclear molding |

> **Mnemonic for Cytological Features of HSV: "The 3 M's and a Cow"**
> *   **M** - **M**ultinucleation (formation of multinucleated giant cells)
> *   **M** - **M**olding of nuclei (nuclei fit tightly together like jigsaw puzzle pieces)
> *   **M** - **M**argination of chromatin (chromatin is pushed to the nuclear rim)
> *   **Cow** - **Cow**dry Type A inclusions

#### Complications and Clinical Significance
*   **HIV Co-infection:** HSV-2 infection significantly increases the risk of [[HIV  AIDS|HIV transmission]] and acquisition (by 2- to 3-fold). This is due to mucosal ulceration and localized dampening of the immune response, providing an entry portal for HIV.
*   **Neonatal Herpes:** A severe, often fatal complication.
    *   **Mechanism:** Transmitted vertically to neonates during passage through an infected birth canal of a mother who is actively shedding the virus.
    *   **Manifestations:** In neonates, HSV-2 infection is usually fulminant, causing generalized lymphadenopathy, splenomegaly, and necrotic foci distributed throughout the [[Anantomical development of lungs|lungs]], liver, [[Adrenal Glands - Anatomy and Physiology|adrenal glands]], and [[central nervous system]] (CNS).
    *   **Obstetric Management:** If active viral shedding or visible herpetic lesions are present at the onset of labor, the baby must be delivered via caesarean section to prevent vertical transmission.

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
