---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 501
---

# Lymphatic Filariasis

### Etiology and Agents
Lymphatic filariasis is a tissue nematode infection caused by a group of filarial worms. To remember the primary causative agents, you can use the mnemonic **WBB**:
*   **[[Wuchereria bancrofti]]**: Responsible for the vast majority of classical lymphatic filariasis cases worldwide.
*   **[[Brugia malayi]]**: Causes a similar but distinct form of the disease.
*   **Brugia timori**: A less common agent also associated with the disease.

### Habitat and Morphology
*   **Habitat**: The adult worms reside in the lymphatic system, [[lymph nodes]], skin, and subcutaneous tissues of the human host.
*   **Adult worms**: They are slender, round, and can survive for many years within the host's body, leading to chronic inflammatory conditions.
*   **[[Lymphatic Filariasis\|Microfilariae]]**: The female worms produce large numbers of highly motile, thread-like first-stage larvae (L1) called microfilariae, which circulate in the bloodstream.

**Table: Morphological Differences in Microfilariae**
| Feature | Wuchereria bancrofti | Brugia malayi |
| :--- | :--- | :--- |
| **Sheath** | Present | Present |
| **Tail tip nuclei** | Absent (no nuclei at the tail tip) | Present (2 nuclei at the tail tip) |

### Life Cycle
*   **Definitive host**: Man.
*   **Intermediate host**: Mosquito. *W. bancrofti* is principally transmitted by the **[[Lymphatic Filariasis|Culex quinquefasciatus]]** mosquito, while other vectors like *Anopheles* and *Aedes* may also be involved in transmission.
*   **Infective form**: Third-stage filariform larvae (**L3 larvae**).
*   **Mode of Transmission**: Humans acquire the infection when an infected female mosquito deposits the infective L3 larvae onto the skin during a blood meal.

> [!warning] Diagram Alert
> Life cycle of Wuchereria bancrofti showing transmission via mosquito bite, development of larvae in the human lymphatic system, and the uptake of microfilariae by a feeding mosquito

### Pathogenesis and Clinical Features
The clinical spectrum of lymphatic filariasis ranges from asymptomatic infection to severe chronic disease.

#### Chronic Obstructive and Inflammatory Conditions
*   Prolonged survival of adult worms in the lymphatics causes severe blockage and robust inflammatory responses.
*   This manifests clinically as **[[elephantiasis]]** (massive swelling and thickening of the limbs) and **[[hydrocele]]** (fluid accumulation in the scrotum).

#### Immune Complex-Mediated Manifestations
*   Circulating immune complexes containing microfilarial antigens can deposit in various organs.
*   **Kidneys**: Deposition can lead to [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]], [[hematuria]], and [[proteinuria]].
*   **Joints**: Can cause localized filarial arthritis.

#### Tropical Pulmonary Eosinophilia (TPE)
*   Also known as **Meyers Kouwenaar syndrome** or **Weingarten's syndrome**.
*   It is characterized by the entrapment of microfilariae in the lungs, spleen, liver, and lymph nodes.
*   This entrapment leads to pronounced [[Chronic Liver Disease|hepatosplenomegaly]] and lymphadenopathy.

### Laboratory Diagnosis

#### 1. Microscopy
The demonstration of microfilariae is the gold standard for diagnosing lymphatic filariasis.
*   **Specimens**: A [[Myelophthisic Anemia#Peripheral Blood Smear|peripheral blood smear]] is the investigation of choice, but microfilariae may occasionally be found in hydrocele fluid or urine.
*   **Timing of Collection**: Blood is ideally collected at night due to the nocturnal periodicity of the parasites. 
*   **DEC provocation test**: If daytime collection is necessary or if microfilariae are not easily found, a dose of DEC is given to the patient. Blood is collected 30-60 minutes later, as the drug provokes the microfilariae to enter the peripheral circulation.
*   **Staining**: Thick smears can be stained with Leishman's stain, Giemsa stain, or hematoxylin and eosin stain to properly visualize the protective sheath and nuclear arrangement. 
*   **Direct wet mount**: Used to demonstrate the characteristic serpentine movement of live microfilariae.

#### 2. Immunodiagnostic Methods
*   **Antigen detection**: Highly specific and sensitive [[Enzyme-Linked Immunosorbent Assay|ELISA]] and Immunochromatographic test (ICT) formats are available for detecting circulating filarial antigens.
*   **Antibody detection**: Can be performed using ELISA, Indirect Hemagglutination Assay (IHA), or Indirect Fluorescent Antibody (IFA) tests.

#### 3. Molecular Methods
*   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR)**: Highly sensitive molecular tests can detect parasitic DNA in the blood, even at very low levels of microfilaremia (detecting as little as one microfilaria per mL of blood).

#### 4. Additional Findings and Imaging
*   **Blood tests**: Marked **[[Pulmonary Eosinophilia|eosinophilia]]** (absolute eosinophil count > 3000/µL) and significantly elevated **serum IgE** levels are strongly indicative of infection.
*   **Imaging**:
    *   **[[Ultrasonography]] (USG)**: Can demonstrate the "filarial dance sign" (the serpentine movement of live adult worms within the dilated lymphatic vessels of the scrotum).
    *   **X-ray**: May reveal dead and calcified worms, or pulmonary infiltrates in patients with Tropical Pulmonary Eosinophilia.
*   **Xenodiagnosis**: Uninfected mosquitoes are allowed to feed on the patient and are later dissected to identify developing microfilariae, which is helpful in detecting low-density microfilaremia.

### Treatment
*   **Drug of Choice**: **[[Diethylcarbamazine#Diethylcarbamazine|Diethylcarbamazine]]** (DEC). It is highly effective as it rapidly clears microfilariae from the blood and slowly kills the adult worms.
*   **Combination Therapy**: A combination of diethylcarbamazine and **[[albendazole]]** is also frequently utilized for effective treatment and in mass drug administration programs.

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
