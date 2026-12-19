---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 169
---

### Epidemiology and Prevention of Ebola Virus Disease

**Agent Factor**
Ebola virus disease (EVD), formerly known as Ebola haemorrhagic fever, is a severe and often fatal infectious disease. 
*   **Family:** *Filoviridae*.
*   **Genome:** Single-stranded (ss) negative-strand RNA virus.
*   **Species:** It comprises five distinct species:
    1.  *Zaire ebolavirus*
    2.  *Reston ebolavirus*
    3.  *Sudan ebolavirus*
    4.  *Tai ebolavirus*
    5.  *Bundibugyo ebolavirus*

> **Mnemonic to remember Ebola species:** 
> 🦓 "**Z**ebras **R**un **S**uddenly **T**oward **B**ats"
> (*Z*aire, *R*eston, *S*udan, *T*ai, *B*undibugyo)

**Natural Host and Reservoir**
*   Fruit bats are considered the most likely natural reservoir for the Ebola virus.
*   Other animals, such as chimpanzees, gorillas, and monkeys, act as incidental hosts. 

**Incubation Period**
*   The incubation period ranges strictly from **2 to 21 days**.
*   *Clinical Relevance:* Patients are **not infective** during this incubation period. Asymptomatic cases do not spread the infection, which is a critical detail for triaging and isolating contacts.

**Modes of Transmission**
Transmission requires direct contact and does *not* occur through the air, water, or food.
*   **Animal-to-Human Transmission:** Occurs through direct contact with the blood, organs, body secretions, or other bodily fluids of infected animals (e.g., fruit bats, chimpanzees, gorillas, monkeys).
*   **Human-to-Human Transmission:** Spread is heavily dependent on direct contact with the body fluids of an infected, symptomatic person. Sexual transmission is also possible.
*   **Fomite Transmission:** Exposure to objects like contaminated needles or linens. 

> **Mnemonic for highly contagious body fluids in EVD:**
> 🩸 "**V**ery **F**ast **B**lood **S**preads **S**uddenly **T**hrough **U**nclean **S**emen" 
> (*V*omit, *F*eces, *B*lood, *S*weat, *S*aliva, *T*ears, *U*rine, *S*emen).

> [!warning] Diagram Alert
> Flowchart demonstrating the transmission cycle of Ebola Virus from bat reservoirs to non-human primates and human-to-human transmission vectors

**Clinical Picture**
The disease is characterized by a rapid and severe progression:
*   **Early Symptoms:** Sudden onset of fever, intense weakness, muscle pain, headache, and sore throat.
*   **Progressive Symptoms:** Followed rapidly by vomiting, diarrhoea, a rash, and impaired kidney and liver functions.
*   **Late/Severe Manifestations:** Both internal and external bleeding (haemorrhagic manifestations) occur as the disease progresses.
*   **Case Fatality Rate (CFR):** Exceptionally high, reported to be around 40% and can reach up to 70% depending on the outbreak.

**Diagnosis**
Diagnosing Ebola early can be difficult because initial symptoms (like fever) are non-specific. Confirmation requires specialized laboratory testing on patient samples:
| **Diagnostic Modality** | **Details** |
| :--- | :--- |
| **Serology** | Antibody capture enzyme-linked immunosorbent assay (ELISA). |
| **Antigen Testing** | Antigen capture detection tests. |
| **Neutralization** | Serum neutralization tests. |
| **Molecular** | Reverse transcriptase polymerase chain reaction (RT-PCR) assay. |
| **Advanced/Culture** | Electron microscopy and virus isolation by cell culture. |

**Treatment and Management**
*   Currently, there is no specific licensed treatment for the disease. *(Note: Oseltamivir is completely ineffective against Ebola).*
*   **Supportive Care:** Intensive supportive care is the cornerstone of management and significantly reduces mortality.
*   **Rehydration:** Patients are frequently severely dehydrated; rigorous oral or intravenous rehydration with electrolyte solutions is absolutely essential.
*   *New drug therapies* and preventative medications are continuously being evaluated.

**Vaccination**
*   According to traditional program guidelines outlined in the texts, there is **no established vaccine** available for general public use against Ebola. 

**Prevention and Control**
Since specific definitive treatments and vaccines are lacking, preventing transmission is the only way to halt an outbreak:
1.  **Strict Isolation:** Symptomatic individuals must be heavily quarantined and isolated. 
2.  **Infection Control Protocols:** Healthcare workers must employ rigorous specific infection control measures, using full Personal Protective Equipment (PPE) to avoid exposure to any bodily fluids.
3.  **Safe Practices:** Extreme caution must be used when handling needles or objects potentially contaminated with infected secretions. Safe burial practices are required to prevent transmission from deceased bodies.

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
