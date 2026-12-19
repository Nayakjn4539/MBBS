---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 193
---

# Herpes Simplex virus - 1

### Classification and Morphology
*   **Family**: [[Herpesviridae]]
*   **Subfamily**: Alphaherpesvirinae (characterized by a relatively rapid, cytocidal growth cycle and the ability to establish latency in nerve ganglia).
*   **Genome**: Linear double-stranded DNA (dsDNA) containing 125-240 kbp nucleotides.
*   **Capsid**: Icosahedral capsid composed of 162 capsomeres.
*   **Tegument**: An amorphous, proteinaceous layer located between the capsid and the envelope, containing virus-coded enzymes and transcription factors essential for the initiation of the infectious cycle.
*   **Envelope**: A lipid bilayer derived from the host's nuclear membrane, studded with virus-coded glycoprotein spikes that bind to specific host cell receptors.

> [!warning] Diagram Alert
> Schematic diagram of Herpes Simplex Virus 1 showing the outer lipid envelope with glycoprotein spikes, the intermediate amorphous tegument layer, the inner icosahedral capsid, and the central linear dsDNA core

### Epidemiology and Transmission
*   **Primary Target**: Usually confined to areas *above the waist*.
*   **Transmission**: Spread via direct contact with virus-containing secretions (primarily infected saliva) or via direct contact with active mucosal/cutaneous lesions.
*   **Common Modes**: Kissing, sharing utensils, or touching saliva-contaminated fingers.

### Pathogenesis
The clinical outcome depends on the virulence of the pathogen and the host's immune defense mechanisms. The typical cycle proceeds in three phases:
1.  **Primary Infection**: 
    *   The virus binds to host cell receptors and undergoes a lytic replication cycle in the [[Simple diffusion|epithelial cells]] of the mucosal surface or skin.
    *   This rapid multiplication results in the formation of typical painful vesicles and shallow ulcers.
    *   In immunocompetent hosts, cytotoxic T lymphocytes kill the infected cells, limiting the local spread.
2.  **Establishment of Latency**: 
    *   The virus invades local sensory nerve endings and is transported via *retrograde axonal flow* to the trigeminal ganglia.
    *   It remains in a dormant, non-replicating state, maintained by specific micro-RNAs that prevent host cell death.
3.  **Reactivation**: 
    *   Triggered by factors like fever, hormonal changes, physical stress, or UV light.
    *   The virus travels via *anterograde transport* down the sensory nerve to the epidermis, causing recurrent infections (which are often milder due to pre-existing humoral immunity but result in significant viral shedding).

### Clinical Manifestations

| Organ System | Disease Manifestations | Key Clinical Features & Complications |
| :--- | :--- | :--- |
| **Oropharyngeal** | Gingivostomatitis <br> Pharyngitis / Tonsillitis | Most common primary infection, especially in young children. Presents with painful vesicles/ulcers, fever, and myalgia. |
| **Mucocutaneous** | Herpes labialis | Most frequent recurrent lesion; presents as clustered vesicles ("cold sores" or "fever blisters") at the mucocutaneous junction of the lips. |
| **Ocular** | Keratoconjunctivitis | Can lead to severe corneal scarring. It is the second most common cause of corneal blindness in the US (after trauma). |
| **Central Nervous System** | Viral [[Arboviral Encephalitis\|Encephalitis]] | Most common cause of acute sporadic viral encephalitis; classically affects the temporal lobe. Associated with high mortality (~70%) and neurological deficits if left untreated. |
| **Cutaneous** | Herpetic whitlow <br> Herpes gladiatorum | **Whitlow**: Painful vesicular lesions on the fingers (an occupational hazard for dentists/hospital personnel). <br> **Gladiatorum**: Skin lesions seen in wrestlers. |

*Mnemonic to remember the core features of HSV-1:*
**C-O-A-T**
*   **C**old sores (Herpes labialis)
*   **O**cular and **O**ral manifestations
*   **A**bove the waist
*   **T**rigeminal ganglia (site of latency)

### Laboratory Diagnosis
*   **Cytopathology (Direct Microscopy)**: 
    *   A [[Tzanck smear]] is prepared from scrapings of the ulcer/vesicle base and stained with Giemsa or Wright's stain.
    *   Reveals characteristic multinucleated giant cells (Tzanck cells) and **Cowdry type A** intranuclear inclusions (also known as Lipschultz bodies).
*   **Viral Antigen Detection**: Direct immunofluorescence (Direct-IF) or immunoperoxidase staining using specific monoclonal antibodies detects early viral proteins directly in clinical specimens within 24 hours.
*   **Molecular Methods**: [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) is the most sensitive method. It is the gold standard for diagnosing HSV encephalitis by detecting viral DNA in the [[cerebrospinal fluid]].
*   **Virus Isolation**: Cultured in human cell lines (e.g., human embryonic kidney cells). Viral growth is indicated by cytopathic effects (CPE) such as diffuse cell rounding, ballooning, and syncytia formation.

### Treatment
Herpesviruses encode their own specific enzymes, providing excellent selective targets for antiviral drugs that remain relatively non-toxic to normal host cells.
*   **Mechanism of Action**: Nucleoside analogs must be activated (phosphorylated) by the viral enzyme thymidine kinase. Once activated, they act as selective inhibitors of viral [[DNA polymerase]].
*   **Primary Drugs**:
    *   **[[Acyclovir]]**: The drug of choice for primary infections, neonatal herpes, and IV administration for encephalitis. 
    *   **[[Famciclovir]]** & **[[Valacyclovir]]**: Prodrugs offering greater bioavailability and more convenient dosing.
    *   **Penciclovir**: Used topically for mucocutaneous infections.
*   **Resistant Strains**: Mutants with altered thymidine kinase are resistant to acyclovir. These are treated with **[[Foscarnet]]** (a pyrophosphate analog that directly inhibits DNA polymerase without requiring kinase activation). 
*(Note: These drugs do not cure the latent state but minimize symptomatic recurrence and viral shedding.)*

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
