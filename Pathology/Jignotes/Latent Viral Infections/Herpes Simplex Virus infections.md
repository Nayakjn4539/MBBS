---
status: pending
tags: []
subject: Pathology
topic: Latent Viral Infections
up: 269
---

# Herpes Simplex Virus infections

### Virology and Characteristics
* [[Herpes simplex virus]] (HSV) is a large, encapsulated virus featuring a double-stranded DNA genome.
* It is classified as an $\alpha$-group virus, characterized by its ability to infect [[Simple diffusion|epithelial cells]] and establish a latent infection within neurons.
* HSV consists of two closely related but serologically distinct types: Herpes simplex virus-1 (HSV-1) and Herpes simplex virus-2 (HSV-2).

### Pathogenesis and The Mechanism of Latency
* **Primary Infection:** The virus replicates in the skin and mucous membranes at the site of entry (typically the oropharynx for HSV-1 and the genitals for HSV-2), producing infectious virions and characteristic vesicular lesions of the [[epidermis]].
* **Retrograde Transport:** Viral nucleocapsids spread to sensory neurons innervating the primary infection site and are transported retrograde along axons to the neuronal cell bodies, establishing latency.
* **Latent Phase:** During this dormant period, viral DNA resides within the [[nucleus]] of the neuron, but no viral proteins are produced. Instead, only latency-associated viral RNA transcripts (LATs) are synthesized. LATs confer resistance to [[apoptosis]], silence lytic gene expression via heterochromatin formation, and act as precursors for micro-RNAs.
* **Reactivation:** The virus periodically reactivates, traveling anterograde from the neurons back to the skin or mucous membranes to cause recurrent symptoms. Reactivation is linked to a methylation/phosphorylation process triggered by cellular stress response pathways in the host.
* **Immune Evasion:** HSV successfully evades the host immune system by inhibiting the class I MHC recognition pathway and synthesizing decoy receptors that bind complement inhibitors and the Fc domain of immunoglobulin.

> [!warning] Diagram Alert
> flowchart illustrating the initial epithelial infection, retrograde axonal transport to the sensory ganglion, establishment of latency, and subsequent anterograde reactivation to the mucosal surface

### Morphology and Histopathology
* **Gross Pathology:** Infections typically manifest as intraepithelial vesicles (blisters) that frequently rupture, crust over, or form superficial ulcerations.
* **Microscopic Hallmarks:**
  * **Ballooning degeneration:** Affected epidermal cells display marked intracellular edema and swelling.
  * **Cowdry type A intranuclear inclusions:** Infected cells harbor large, pink-to-purple eosinophilic inclusions inside the nucleus. These inclusions consist of virions and viral replication proteins that displace the host chromatin toward the margins of the nuclear membrane.
  * **Multinucleated syncytia:** Due to viral-induced cell fusion, inclusion-bearing, multinucleated giant cells are formed.

> [!warning] Diagram Alert
> microscopic drawing showing intraepithelial vesicles with ballooning degeneration of keratinocytes, multinucleated syncytia, and prominent pink Cowdry type A intranuclear inclusions pushing host chromatin to the edges

*Mnemonic for HSV Histopathology:*
**C-A-B-S**
* **C**owdry type A inclusions
* **A**xonal transport (to reach latency)
* **B**allooning degeneration
* **S**yncytia (multinucleated)

### Clinical Manifestations and Complications
* **Cutaneous and Mucosal Disease:** Presentations range from self-limiting fever blisters (cold sores) and gingivostomatitis (typically bilateral) to [[herpes genitalis]].
* **Herpes simplex keratitis:** HSV-1 is a major infectious cause of corneal blindness. The corneal epithelial disease is due to direct viral damage, while the corneal stromal disease is immune-mediated.
* **Viral encephalitis:** HSV-1 is the primary cause of fatal sporadic [[Rabies|encephalitis]].
  * Infection selectively involves the temporal lobes and the orbital gyri of the frontal lobes.
  * Histology reveals severe [[tissue necrosis]], hemorrhage, and perivascular inflammation.
  * Patients with inherited mutations in TLR3 or its signaling pathway carry a markedly increased risk of HSV encephalitis.
* **Neonatal Infection:** Typically caused by HSV-2 transmitted during passage through the birth canal. It often presents as a fulminating infection causing generalized lymphadenopathy, splenomegaly, and extensive necrotic foci throughout the [[central nervous system]], [[Anantomical development of lungs|lungs]], liver, and adrenals.
* **Visceral Dissemination:** In immunocompromised patients, the virus can cause severe localized or disseminated infections such as necrotizing herpes bronchopneumonia, [[Esophagitis#Herpes Esophagitis|herpes esophagitis]] (often complicated by bacterial/fungal superinfection), and herpes hepatitis leading to liver failure.
* **HIV Synergy:** HSV-2 infection causes mucosal ulceration and dampens the immune response, increasing the risk of [[HIV  AIDS|HIV transmission]] and acquisition significantly (two to fourfold).

### Table: Key Differences and Commonalities in HSV Variants

| Feature | HSV-1 | HSV-2 |
| :--- | :--- | :--- |
| **Primary Target Site** | [[Oropharynx]], facial skin, cornea | Genitals, neonatal infections |
| **Major Neurological Complication** | Viral encephalitis (temporal lobe) | Viral meningitis and neonatal encephalitis |
| **Transmission** | Close personal contact | Close contact, usually sexual; perinatal |
| **HIV Synergy** | Not primarily associated | Increases HIV transmission and acquisition risk |
| **Latency Site** | Neurons (e.g., trigeminal ganglia) | Neurons (e.g., sacral ganglia) |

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
