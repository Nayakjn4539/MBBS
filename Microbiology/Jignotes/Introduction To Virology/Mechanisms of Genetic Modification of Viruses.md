---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Virology
up: 172
---

# Mechanisms of Genetic Modification of Viruses

Viruses undergo genetic modification through various mechanisms, allowing them to adapt to new hosts, evade the immune system, and develop [[drug resistance]]. The primary mechanisms responsible for viral variation include [[mutations]], recombination, and reassortment.

#### 1. Mutations
A mutation is an alteration in the sequence of the viral genome.
*   **Rate of Occurrence**: Mutations occur continuously during every viral infection, typically at a frequency ranging from 10^-4 to 10^-8 mutations per base pair per generation.
*   **Types**:
    *   **Spontaneous mutations**: These arise naturally during cellular division and [[Hepatitis B#Viral Replication|viral replication]].
    *   **Induced mutations**: These occur secondary to exposure to physical agents (such as [[Radiation Carcinogenesis|ultraviolet light]] and irradiation) or chemical mutagens (such as [[5-fluorouracil]]).
*   **RNA vs. DNA Viruses**: RNA viruses exhibit a substantially higher mutation rate because their replication enzymes lack proofreading capabilities. For example, the [[reverse transcriptase]] enzyme of [[HIV  AIDS|HIV]] is highly error-prone, producing approximately 1 to 3 mutations in every newly synthesized virus particle.
*   **[[Influenza|Antigenic Drift]]**: This is a specific form of mutation that involves minor, gradual point mutations in the genes encoding viral proteins. In the [[influenza virus]], this mechanism causes minor antigenic changes in the hemagglutinin and neuraminidase proteins, which are responsible for seasonal epidemics.

#### 2. Recombination
Recombination involves the exchange of genetic material between two distinct viral genomes that coinfect the same host cell.
*   **Mechanism**: The viral polymerase can jump from one template to another during replication, successfully combining mutations from two different genomes into a single, unified virus particle.
*   **Clinical Significance**: HIV exhibits a relatively high rate of recombination. This genetic mixing is a major clinical hurdle in treating the [[Hospital Infection Control|infection]], as it rapidly produces drug-resistant variants and allows the virus to successfully evade multidrug therapy.

#### 3. Reassortment
Reassortment is a specialized form of genetic exchange that is strictly limited to viruses containing a segmented RNA genome.
*   **Mechanism**: When a single host cell is simultaneously infected by two different strains of a segmented virus, the newly synthesized RNA segments from both parents can be shuffled and packaged randomly into progeny virions.
*   **Clinical Significance**:
    *   This process yields an entirely new viral strain with a mix of genetic segments from both parent viruses.
    *   It is the driving force behind **Antigenic Shift**, which produces sudden, major antigenic changes. For example, a marked antigenic shift in the influenza virus caused the H1N1 subtype to be abruptly replaced by H2N2. These dramatic shifts frequently result in massive worldwide pandemics.

> [!warning] Diagram Alert
> mechanism of genetic reassortment in a host cell infected by two different strains of a segmented virus like influenza

#### Mnemonic for Segmented Viruses
Segmented viruses are the *only* ones capable of genetic reassortment. You can easily remember the medically relevant segmented virus families using the mnemonic **BOAR**:
*   **B** - Bunyaviridae (e.g., Hantaan virus, LaCrosse encephalitis virus—contains 3 segments)
*   **O** - Orthomyxoviridae (e.g., Influenza virus—contains 8 segments)
*   **A** - Arenaviridae (e.g., Lassa virus, Lymphocytic choriomeningitis virus—contains 2 segments)
*   **R** - Reoviridae (e.g., [[Acute Diarrhoeal Diseases|Rotavirus]]—contains 10 to 12 segments)

#### Table: Antigenic Drift vs. Antigenic Shift
| Feature | Antigenic Drift | Antigenic Shift |
| :--- | :--- | :--- |
| **Mechanism** | Minor point mutations in the viral genome | Genetic reassortment of segmented genomes |
| **Virus Type** | Can occur in both [[Influenza\|Influenza A]] and B viruses | Only occurs in segmented viruses (notably Influenza A) |
| **Resulting Change** | Minor antigenic changes (e.g., H1 remains H1) | Major, sudden antigenic changes (e.g., H1N1 replaced by H2N2) |
| **Epidemiological Impact** | Causes localized seasonal epidemics | Causes severe worldwide pandemics |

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
