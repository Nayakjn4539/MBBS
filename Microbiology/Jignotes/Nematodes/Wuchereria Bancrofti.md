---
status: pending
tags: []
subject: Microbiology
topic: Nematodes
up: 313
---

# Wuchereria Bancrofti

Wuchereria bancrofti is a medically important somatic nematode belonging to the group of filarial nematodes. It primarily resides in the lymphatic system and is the major causative agent of [[lymphatic filariasis]] worldwide. 

#### 1. Morphology
The parasite exists in multiple morphological forms during its life cycle, with distinct features used for laboratory identification.

*   **Adult worm**: Slender, round, and thread-like. They measure 2–10 cm in length and reside in the [[lymph nodes]] and lymphatic vessels. They can survive for many years, causing chronic obstructive inflammatory conditions.
*   **[[Lymphatic Filariasis\|Microfilariae]] (L1 larvae)**: Produced by the female adult worm, these are highly motile, thread-like larvae that circulate in the bloodstream. They are usually non-pathogenic themselves.
    *   *Defining Microscopic Features*: They are **sheathed** and their **tail tip is free from nuclei** (nuclei do not extend to the very end of the tail).

*Mnemonic: To remember the tail morphology of W. bancrofti: "**W**uchereria is **W**ithout nuclei at the tip."*

> [!warning] Diagram Alert
> Microfilaria of Wuchereria bancrofti under high power microscopy demonstrating the characteristic outer sheath and the nucleus-free tail tip

#### 2. Hosts and Life Cycle
Wuchereria bancrofti completes its life cycle in two hosts (digenetic/heteroxenous).

| Host Type | Specific Host | Role / Stage |
| :--- | :--- | :--- |
| **[[Life cycle of Parasites\|Definitive Host]]** | Man | Harbors the adult worms in the lymphatic system. |
| **Intermediate Host** | Mosquito | Acts as the vector. Primary vector worldwide is ***Culex quinquefasciatus***. *Anopheles* (rural Africa) and *Aedes* (Pacific Islands) can also serve as vectors. |

*   **Infective Form**: L3 filariform larva (Third-stage larva).
*   **Mode of Transmission**: The infective L3 filariform larva is deposited onto the human skin during the blood meal of an infected mosquito. The larvae actively penetrate the bite wound and migrate to the lymphatic system.
*   **Vector Development**: The transmission is **cyclodevelopmental** (only development, no multiplication, takes place inside the mosquito vector).

> [!warning] Diagram Alert
> Flowchart of the life cycle of Wuchereria bancrofti showing transmission from the mosquito vector to the human definitive host, maturation in lymphatics, and release of microfilariae into the blood

#### 3. Clinical Features and Pathogenesis
The clinical spectrum ranges from asymptomatic infection to severe chronic obstructive disease.

**Lymphatic Filariasis**
*   Chronic obstructive and inflammatory conditions of the lymphatic vessels lead to severe localized swellings.
*   **Common Manifestations**: [[Elephantiasis]] (massive swelling of limbs) and [[Hydrocele]] (fluid accumulation in the scrotum).

**Tropical Pulmonary Eosinophilia (TPE)**
*   A severe hyperresponsive immune reaction to the circulating microfilariae entrapped in the lung capillaries.
*   Presents with diffuse pulmonary infiltrates, nocturnal asthma-like cough, and marked blood eosinophilia.
*   **Meyers Kouwenaar Syndrome**: Occurs when microfilariae are entrapped in other reticuloendothelial organs, causing [[Chronic Liver Disease|hepatosplenomegaly]] and lymphadenopathy.

**Immune Complex-Mediated Manifestations**
Circulating immune complexes containing microfilarial antigens deposit in various organs, causing:
*   **Kidneys**: [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]] presenting with [[hematuria]] and [[proteinuria]].
*   **Joints**: Filarial arthritis, typically affecting the knee or ankle.

#### 4. Laboratory Diagnosis
The diagnosis relies heavily on the demonstration of the parasite or its antigens in clinical specimens.

**Microscopy (Detection of Microfilariae)**
*   **Specimen**: [[Acute Myeloid Leukemia#Peripheral Blood|Peripheral blood]] (most common), hydrocele fluid, or occasionally urine/sputum.
*   **Direct Wet Mount**: Demonstrates the active, serpentine movement of live microfilariae.
*   **Thick Blood Smear**: Stained with Giemsa stain, Leishman's stain, or Hematoxylin and Eosin stain to visualize the sheath and the nucleus-free tail tip.
*   **Timing of Collection**: Due to **nocturnal periodicity** (microfilariae circulate in peripheral blood mostly at night), blood is typically collected between 10:00 PM and 2:00 AM.
*   **DEC provocation test**: If daytime collection is necessary, a daytime dose of [[Diethylcarbamazine#Diethylcarbamazine|Diethylcarbamazine]] (DEC) is administered. Blood is collected 30–60 minutes later, as the drug forces the microfilariae into the peripheral circulation.
*   **Concentration Techniques**: Membrane filtration, Knott's concentration, or Quantitative Buffy Coat (QBC) examination using acridine orange stain under UV light can increase sensitivity.

**Imaging Methods**
*   **[[Ultrasonography]] (USG)**: Highly specific for live adult worms. It demonstrates the **Filarial dance sign**, which is the continuous serpentine movement of adult worms within dilated and tortuous lymphatic vessels, primarily in the scrotum.
*   **Chest X-ray**: Useful for detecting diffuse pulmonary infiltrates in Tropical pulmonary eosinophilia or visualizing dead, calcified worms.

**Immunological and Molecular Methods**
*   **Antigen Detection**: [[Enzyme-Linked Immunosorbent Assay|ELISA]] and Immunochromatographic test (ICT) can detect circulating crude parasitic extracts.
*   **Antibody Detection**: ELISA, Indirect hemagglutination assay (IHA), or Indirect fluorescent antibody test (IFA).
*   **Molecular**: [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) and PCR-RFLP can detect minute amounts of parasitic DNA in blood.

**Other Supportive Findings**
*   **[[Pulmonary Eosinophilia|Eosinophilia]]**: Absolute eosinophil count > 3000/µL.
*   **Elevated Serum IgE**: Often > 1000 ng/mL.

#### 5. Treatment and Management
Antiparasitic therapy aims to clear microfilariae and, slowly, the adult worms.

| Drug Class | Agent | Mechanism / Notes |
| :--- | :--- | :--- |
| **Drug of Choice** | **Diethylcarbamazine (DEC)** | Given at 6 mg/kg daily for 12 days. Kills both microfilariae and adult worms (adults are cleared slowly). |
| **Alternative agents** | **[[Albendazole]]** | Causes loss of cytoplasmic microtubules, impairing glucose uptake and depleting glycogen stores. |
| | **[[Ivermectin]]** | Interferes with nervous system and muscle function by enhancing inhibitory neurotransmission. Clears microfilariae rapidly. |
| **Adjunct Therapy** | **[[Doxycycline]]** | Specifically targets and kills **Wolbachia**, an obligate intracellular symbiotic bacterium required by the filarial nematode for survival and embryogenesis. |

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
