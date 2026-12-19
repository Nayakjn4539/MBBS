---
status: pending
tags: []
  [
    Borreliosis,
    Lyme_disease,
    Relapsing_fever,
    Borrelia_burgdorferi,
    Borrelia_recurrentis,
    Erythema_migrans,
    Myocarditis,
  ]
subject: Microbiology
topic: Cvs
up: 492
---

# Borreliosis

`Borreliosis refers to infections caused by the `spirochetes belonging to the genus `Borrelia. These bacteria are responsible for two major human diseases: [[Lyme disease]] and [[Relapsing fever]]. From a cardiovascular standpoint, these infections can disseminate to the heart, leading to severe `cardiac complications.

#### Morphology of Borrelia

- **Size and Shape:** They are larger than other `spirochetes`, measuring 10–30 µm in length and 0.2–0.5 µm in breadth.
- **Structure:** They contain 3–10 wide spirals and 7–11 `endoflagella attached subterminally at each pole.
- **Microscopy and Staining:** Unlike most bacteria, they are poorly Gram-stained. They are best visualized using a `dark ground microscope, [[silver impregnation]], or via a `Giemsa stain and `Wright stain on a [[Myelophthisic Anemia#Peripheral Blood Smear|peripheral blood smear]].

> [!warning] Diagram Alert
> ultrastructure of borrelia showing wide spirals and polar endoflagella

### Lyme Disease (Lyme Borreliosis)

`Lyme disease` is the most common arthropod-transmitted disease in the United States and is caused by the [[Borrelia burgdorferi]] sensu lato complex.

**Etiology and Transmission**

- **Pathogens:** `Borrelia burgdorferi sensu stricto (sole cause in the US), `Borrelia garinii, and `Borrelia afzelii (found in Europe and Asia).
- **Vector:** Transmitted by the bite of an infected `Ixodes tick. The tick must be attached for at least 24 hours to transmit an infectious dose.
- **Reservoir and Hosts:** `Rodents and mice serve as primary reservoirs, while `deer and other mammals act as hosts for the ticks.

**Clinical Stages and Cardiovascular (CVS) Involvement**
The disease progresses through three distinct phases if left untreated:

1.  **Stage 1 (Early Localized):** Begins 3 to 32 days after the tick bite. Characterized by a circular red lesion with a clear center called erythema migrans, frequently accompanied by `flulike symptoms.
2.  **Stage 2 (Early Disseminated):** Occurs weeks to months later as the organism spreads via the [[blood]] or `lymphatics. **CVS manifestation:** Development of `cardiac complications`and`cardiac dysfunction. Other symptoms include [[arthritis]], `arthralgia, and `neurologic complications such as `meningitis.
3.  **Stage 3 (Late Disseminated):** Arises months to years later, causing chronic `arthritis`, progressive `central nervous system disease, and chronic `cardiac dysfunction`.

**Laboratory Diagnosis**

- **Serology:** A two-stage testing process is recommended. It begins with an [[enzyme-linked immunosorbent assay]] (ELISA), and if positive, is confirmed by a `Western blot.
- **Culture:** The bacteria can be cultured in specialized BSK medium (`Barbour-Stoenner-Kelly medium) incubated at 34°C, but it is difficult and takes up to two months.
- **Molecular:** [[Molecular Diagnostics|Polymerase chain reaction]] ([[PCR]]) detecting specific [[DNA]] is highly superior for `joint fluid but has poor sensitivity in blood or [[cerebrospinal fluid]].

**Treatment**

- **Early Stages:** Oral [[doxycycline]] is the drug of choice for 14-21 days (amoxicillin for children).
- **CVS and CNS Involvement:** Intravenous `ceftriaxone is indicated for 14–28 days.

### Relapsing Fever

`Relapsing fever` is an acute infection characterized by recurrent episodes of fever. It exists in two major epidemiologic forms.

**Types of Relapsing Fever**

| Feature               | Epidemic Relapsing Fever               | Endemic Relapsing Fever                                      |
| :-------------------- | :------------------------------------- | :----------------------------------------------------------- |
| **Causative Agent**   | `Borrelia recurrentis                  | Borrelia duttoni, `Borrelia hermsii, `Borrelia turicatae |
| **Vector**            | `Human body louse (`Pediculus humanus) | Soft-bodied ticks (`Ornithodoros species)                |
| **Transmission Mode** | Crushing the louse on abraded skin     | Tick bite                                                    |
| **Reservoir**         | Humans                                 | `Rodents` and ticks (transovarial passage)                   |

_Table data drawn from sources_

**Clinical Features and Cardiovascular (CVS) Involvement**

- **Fever Pattern:** Abrupt onset of high fever, `severe headache, and `myalgia lasting 3 to 5 days, during which spirochetes are abundant in the blood. This is followed by an afebrile period of 4 to 10 days before the symptoms recur.
- **Complications:** `Hemorrhages (petechiae, epistaxis) are common in the epidemic form.
- **CVS Manifestation:** In fatal cases, the `spirochetes` aggressively invade vital organs, including the heart, resulting in severe [[myocarditis]] and [[shock]].

**Laboratory Diagnosis**

- **Microscopy:** The primary diagnostic method involves identifying loosely coiled `spirochetes` in a `Giemsa stain` or `Wright stain` of a `peripheral blood smear` obtained during the febrile stage.
- **Other tests:** A `quantitative buffy coat analysis offers higher sensitivity.

**Treatment**

- `Doxycycline`, [[erythromycin]], or `penicillin are the effective treatments.
- A single dose is used for epidemic relapsing fever, while a 7–10 day course is required for `endemic relapsing fever.

> [!warning] Diagram Alert
> flowchart comparing the transmission cycles of epidemic versus endemic relapsing fever

### Memory Aids

- **Mnemonic for Lyme Disease features (MACE):**
  **M** - `Meningitis`
  **A** - `Arthritis`
  **C** - `Cardiac complications`
  **E** - `Erythema migrans`
- **Mnemonic for Relapsing Fever Vectors:**
  **Epi**demic = **Epi**c Louse (transmitted by louse crushing).
  **En**demic = **En**vironmental Ticks (transmitted by tick bites).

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
