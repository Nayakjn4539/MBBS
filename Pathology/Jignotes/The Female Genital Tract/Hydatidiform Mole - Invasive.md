---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 834
---

# Hydatidiform Mole - Invasive

# Invasive Hydatidiform Mole (Chorioadenoma Destruens)

### Definition and Overview
An **invasive mole** is a locally destructive and aggressive variant of [[gestational trophoblastic disease]]. It is characterized by the penetration of molar tissue deep into the uterine wall (myometrium) and frequently acts as a source of severe [[haemorrhage]]. 

**Synonyms:** [[Chorioadenoma destruens]], Destructive mole.

> [!warning] Diagram Alert
> Gross and microscopic appearance of an invasive mole demonstrating swollen, hydropic chorionic villi penetrating deep into the myometrium

### Pathogenesis and Biological Behavior
* **Origin:** Almost always develops as a sequela of a pre-existing [[hydatidiform mole]] (most commonly a complete mole).
* **Invasiveness:** The tissue aggressively invades the myometrium and can breach [[blood vessels]].
* **Embolization:** Molar tissue can embolize through the vascular system and occasionally reach the [[Anantomical development of lungs|lungs]].
* **Nature of Lesion:** Despite its destructive and invasive capacity, it is classified as a morphologically benign lesion. It does not possess the frankly malignant, villi-less anaplasia seen in [[choriocarcinoma]].

### Morphological Features

#### Gross Pathology
* **Myometrial Penetration:** The uterine wall shows visible macroscopic invasion by the molar tissue.
* **Tissue Appearance:** Appears as a destructive, hemorrhagic mass burrowing into the uterine muscle.
* **Complications:** The deep penetration can lead to extensive haemorrhage and, in severe cases, life-threatening uterine rupture.

#### Microscopic Pathology
* **Classic Mole Histology:** The microscopic appearance is identical to that of a classic mole. 
* **Chorionic Villi:** Characterized by the presence of large, hydropic (oedematous), and avascular chorionic villi.
* **Trophoblasts:** Accompanied by prominent trophoblastic proliferation.
* **Defining Feature:** The diagnostic hallmark is the demonstration of these characteristic molar structures actively infiltrating the myometrium and, occasionally, the local blood vessels.

### Clinical and Laboratory Findings
* **Clinical Presentation:** Patients typically present with persistent, irregular vaginal bleeding following the surgical evacuation of a previous mole. The locally destructive nature poses a significant risk for severe haemorrhage.
* **Biochemical Marker:** The condition is *always* associated with a persistent elevation of Î²-hCG levels. Regular monitoring of serum Î²-hCG is critical for diagnosis and follow-up.

### Comparison Table: Classic Mole vs. Invasive Mole

| Feature | Classic Mole | [[Invasive Mole]] |
| :--- | :--- | :--- |
| **Behavior** | Confined to the uterine cavity | Invades into the myometrium and blood vessels |
| **Microscopic appearance** | Hydropic villi + trophoblastic proliferation | Identical to classic mole, but located deep within muscle tissue |
| **Potential for Haemorrhage** | Moderate | High (due to myometrial and vascular destruction) |
| **Distant Spread** | Absent | May rarely embolize to the lungs |
| **Biochemical profile** | Markedly elevated Î²-hCG | Persistently elevated Î²-hCG levels after initial mole evacuation |

### Mnemonic to Remember Invasive Mole Features
Remember the acronym **MOLE IN V**iew:
* **M**yometrial invasion
* **O**edematous chorionic villi (classic mole histology)
* **L**ungs (rare site of vascular embolization)
* **E**levated Î²-hCG levels (persistent)
* **I**nvasive but benign lesion
* **N**ecrosis and haemorrhage
* **V**ascular invasion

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
