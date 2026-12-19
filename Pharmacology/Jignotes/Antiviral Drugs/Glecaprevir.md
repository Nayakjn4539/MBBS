---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1117
---

# Glecaprevir

### Glecaprevir: Overview and Indications

Glecaprevir is a highly effective antiviral medication utilized exclusively in the management of [[Hepatitis C|Hepatitis C virus]] (HCV) infections. It belongs to a revolutionary class of medications known as Direct-acting antivirals (DAAs). 

In clinical practice, Glecaprevir is not used as a monotherapy; instead, it is co-formulated into a fixed-dose combination with [[Pibrentasvir]] (often abbreviated as GLE/PIB) to treat hepatic viral infections. 

### Mechanism of Action

The mechanism of Glecaprevir centers on halting the viral replication cycle by targeting a specific viral enzyme:

*   **Target Enzyme:** Glecaprevir acts as a potent inhibitor of the NS3/4A protease. *(Please note: The specific classification of glecaprevir matching the "-previr" suffix to the NS3/4A class is standard pharmacological knowledge not explicitly detailed in the provided sources; independent verification is recommended.)*
*   **Pathophysiological Blockade:** The HCV RNA genome is translated by the host cell into a single, massive polyprotein. The NS3/4A protease is the viral enzyme responsible for cleaving this polyprotein into individually active, functional proteins. 
*   **Result:** By preventing this crucial processing step, Glecaprevir effectively shuts down the assembly and maturation of new viral particles.

> [!warning] Diagram Alert
> flowchart showing the HCV life cycle and the specific intracellular sites of action for NS3/4A protease inhibitors preventing polyprotein cleavage

### Combination Therapy: Glecaprevir / Pibrentasvir

The combination of Glecaprevir with Pibrentasvir provides a synergistic blockade of the Hepatitis C virus life cycle:

1.  **Glecaprevir**: Inhibits the NS3/4A protease (stopping protein processing).
2.  **Pibrentasvir**: Acts as an NS5A replication complex inhibitor. The NS5A protein is essential for forming a membranous web that serves as the primary platform for viral replication.

By targeting both the polyprotein cleavage and the replication platform formation, this dual therapy drastically reduces viral load and prevents the emergence of resistance.

### Pharmacological Class Features and Drug Interactions

While specific pharmacokinetic data for Glecaprevir is limited in the provided sources, it shares critical class features with other Direct-acting antivirals:

*   **Enzyme Metabolism:** DAAs are frequently metabolized by hepatic Cytochrome P450 enzymes, particularly the CYP3A4 isoenzyme.
*   **Transporter Interactions:** These drugs often inhibit or act as substrates for the P-glycoprotein (P-gp) efflux pump.
*   **Contraindications:** Because of these metabolic pathways, co-administration with strong CYP3A4 inducers is contraindicated due to the risk of drastically reduced antiviral efficacy. 
*   **Gastric pH:** Absorption of certain DAAs can be heavily influenced by gastric pH. Patients taking Proton-pump inhibitors may need to alter their dosing schedules or take the medication under fasted conditions to ensure proper absorption.

### Nomenclature of Direct-Acting Antivirals (DAAs)

Understanding the suffix of the drug name immediately reveals its mechanism of action against HCV. 

| Drug Suffix | Target Enzyme | Mechanism of Action | Clinical Examples |
| :--- | :--- | :--- | :--- |
| **-previr** | NS3/4A protease | Prevents processing of the viral polyprotein into individually active proteins | Glecaprevir, [[Simeprevir]] |
| **-asvir** | NS5A replication complex | Blocks the formation of the membranous web required for viral replication | Pibrentasvir, [[Ledipasvir]], [[Daclatasvir]] |
| **-buvir** | [[NS5B polymerase and its inhibitors#NS5B Polymerase\|NS5B polymerase]] | Inhibits the RNA polymerase responsible for synthesizing new HCV RNA | [[Sofosbuvir]] |

*(Please note: While the specific drug targets and examples like pibrentasvir, ledipasvir, and sofosbuvir are explicitly derived from the sources, the suffix naming convention rule [-previr, -asvir, -buvir] is supplemental pharmacological knowledge provided to enhance understanding. Independent verification of the exact naming conventions is recommended.)*

> **Mnemonic:** 
> How to remember the DAA suffixes for Hepatitis C:
> *   **P**revir = **P**rotease inhibitor
> *   **A**svir = NS5**A** inhibitor
> *   **B**uvir = NS5**B** polymerase inhibitor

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
