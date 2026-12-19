---
status: pending
tags: []
subject: Pathology
topic: Acute Viral Infections
up: 264
---

# West Nile Virus Infection

### Etiology and Classification
[[Arboviruses#West Nile Virus|West Nile virus]] is an arthropod-borne virus (arbovirus) that belongs to the [[Dengue|Flavivirus]] group. It is genetically related to other important viruses in this family, such as the causative agents of [[dengue fever]] and [[yellow fever]]. 

### Epidemiology and Transmission
*   **Geographic Distribution:** Originally endemic in the Old World (Africa, the Middle East, Europe, Southeast Asia, and Australia), it was first detected in the United States in 1999 (during a New York City outbreak) and has since spread widely across North America.
*   **Reservoir:** Infected birds act as the primary reservoir for the virus, developing prolonged viremia. 
*   **Vector:** The virus is primarily transmitted by mosquitoes.
*   **Host:** Humans and other mammals are considered incidental hosts (dead-end hosts) because they do not produce high enough viral titers to infect feeding mosquitoes.
*   **Alternative Routes of Transmission:** Less commonly, human-to-human transmission can occur through [[Cross Matching and Principles of Blood Transfusion|blood transfusion]], [[organ transplantation]], breastfeeding, or transplacental spread. 

> [!warning] Diagram Alert
> Flowchart illustrating the transmission cycle of West Nile Virus involving birds as the primary reservoir, mosquitoes as the amplifying vectors, and humans and other mammals as dead-end incidental hosts

### Pathogenesis
The journey of the virus from inoculation to target organ damage follows a specific sequence:
1.  **Inoculation:** The virus is introduced into the human body via a mosquito bite.
2.  **Initial Replication:** The virus initially replicates within local skin dendritic cells.
3.  **Lymphatic Spread:** These infected [[dendritic cells]] migrate to regional [[lymph nodes]], where further viral replication occurs.
4.  **Systemic Dissemination:** The virus enters the bloodstream, leading to viremia.
5.  **Target Organ Invasion:** In a subset of vulnerable individuals, the virus crosses the Blood-Brain Barrier and directly infects neurons within the [[central nervous system]] (CNS). 

### Clinical Features
The clinical presentation is highly variable and depends on the patient's immune status and age. Older adults and immunosuppressed persons are at the highest risk for severe, life-threatening disease. 

| Clinical State | Frequency | Key Characteristics |
| :--- | :--- | :--- |
| **Asymptomatic Infection** | ~80% | Patients show no clinical signs of illness. |
| **West Nile Fever** | ~20% | Presents as a mild, self-limited acute systemic infection. Symptoms include fever, headache, myalgia, fatigue, anorexia, and nausea. A maculopapular rash is seen in approximately half of these cases. |
| **Neuroinvasive Disease** | ~1 in 150 cases | Severe CNS complications including meningitis, [[Rabies\|encephalitis]], or [[Acute Bacterial Meningitis\|meningoencephalitis]]. It carries a mortality rate of about 10% and leaves many survivors with long-term cognitive and neurologic impairment. |

*Note: Rare systemic complications can also occur, including hepatitis, [[myocarditis]], and [[Acute Pancreatitis|pancreatitis]].*

### Pathology and Morphology
The defining morphologic changes in severe West Nile virus infection are localized to the central nervous system and are primarily observed in autopsy specimens of patients who succumb to the disease. The characteristic histopathologic findings include:
*   **Inflammation:** Perivascular and leptomeningeal [[chronic inflammation]].
*   **Cellular Aggregates:** Formation of microglial nodules.
*   **Neuronal Death:** Neuronophagia (phagocytosis of dead or dying neurons by microglia). 
*   **Location:** The damage predominantly involves the temporal lobes and the brainstem.

### Diagnosis
The diagnosis of West Nile virus infection is generally established via the following laboratory modalities:
1.  **Serology:** The primary method of diagnosis, detecting specific antibodies against the virus.
2.  **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR):** Used to detect viral nucleic acids in serum or cerebrospinal fluid.
3.  **Viral culture:** Can be utilized but is less commonly performed in routine clinical settings.

### Mnemonic for Quick Recall
To remember the key high-yield exam points, use the mnemonic **WEST NILE**:
*   **W**idespread maculopapular rash
*   **E**ncephalitis / Elderly adults at highest risk
*   **S**erology (best initial diagnostic test)
*   **T**emporal lobes and brainstem are primary CNS targets
*   **N**euronophagia and microglial nodules seen on histology
*   **I**ncidental host (Humans)
*   **L**ymph nodes (site of initial replication after dendritic cell transport)
*   **E**ndemic in many parts of the world (Arbovirus/Flavivirus)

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
