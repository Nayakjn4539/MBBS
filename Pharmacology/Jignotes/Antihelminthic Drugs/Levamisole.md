---
status: pending
tags: []
subject: Pharmacology
topic: Antihelminthic Drugs
up: 1218
---

# Levamisole

### Overview and Chemistry
Levamisole is the levorotatory isomer of the racemic molecule tetramisole, belonging to the imidazole derivatives. It is a broad-spectrum anthelmintic drug uniquely characterized by its concurrent properties as an immunomodulator. 

> [!warning] Diagram Alert
> flowchart showing the dual mechanism of action of levamisole on nematode neuromuscular junctions and mammalian immune cells

### Mechanism of Action
Levamisole exhibits two distinct mechanisms of action depending on the target organism (parasite vs. human host):

#### 1. Anthelmintic Action (Nematode Eradication)
*   **Cholinergic Agonism:** It acts as a potent agonist at the L-type nematode nicotinic acetylcholine receptor at the neuromuscular junction of the parasite.
*   **Depolarization and Paralysis:** Activation of this receptor opens the central channel, leading to massive calcium entry and an increase in sarcoplasmic calcium. 
*   **Spastic Contraction:** This rapid influx causes sustained, spastic muscle contraction and spastic paralysis of the worm. The paralyzed worms lose their grip on the intestinal wall and are passively expelled in the feces. *Note: It does not kill parasite ova (eggs).*
*   **Metabolic Inhibition:** It also inhibits the enzyme fumarate reductase, which blocks succinate productionâ€”a critical source of ATP generation for worm survival.

#### 2. Immunomodulatory Action (Mammalian Host)
*   **T-Cell Stimulation:** Levamisole acts as an immunostimulant, primarily restoring depressed T cell function by promoting T-cell activation and proliferation. 
*   **Antibody Production:** It stimulates antibody formation and enhances [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]].
*   **Enzyme Inhibition:** In mammalian cells, it acts as an inhibitor of [[alkaline phosphatase]] in most tissues.

### Clinical Uses

| Category | Indications & Utility |
| :--- | :--- |
| **Helminthic Infections** | Highly effective as a single-dose or short-course treatment for [[ascariasis]] (caused by *[[Ascaris lumbricoides]]*) and hookworm infestations. |
| **Immunomodulation** *(Historical/Restricted)* | Previously used as a disease-modifying antirheumatic drug (DMARD) in[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]]. |
| **Oncology** *(Historical)* | Used as an adjuvant therapy combined with fluorouracil (5-FU) in the treatment of colon cancer. |
| **Dermatology** | Occasionally used as an adjunct in aphthous ulcers and recurrent herpes simplex infections. |

*Note: Due to its severe toxicity profile upon repeated dosing, its use as an immunomodulator and anticancer agent has largely been abandoned, and it has been discontinued for human use in certain countries (like the U.S.).*

### Pharmacokinetics
*   **Absorption:** Rapidly and nearly completely absorbed after oral administration. 
*   **Distribution:** Widely distributed throughout all body tissues and extensively crosses the Blood-Brain Barrier (BBB).
*   **Metabolism:** Extensively metabolized in the liver to completely inactive metabolites.
*   **Excretion:** Primarily excreted via the kidneys into the urine. 
*   **Half-life:** It possesses a relatively short plasma elimination half-life of approximately 4 hours.

### Adverse Effects & Toxicity
When used in short courses (1-2 doses) for helminthiasis, the drug is generally well-tolerated. However, repeated or high doses (as used in immunomodulation or cancer) elicit severe toxicities. 

*   **Gastrointestinal:** Nausea, vomiting, anorexia, and [[Chronic abdominal pain|abdominal pain]].
*   **Central Nervous System (CNS):** Giddiness, fatigue, drowsiness, insomnia, and headache.
*   **Hematological (Severe):** The most dangerous adverse effect is **[[agranulocytosis]]**, which is dose-dependent and the primary reason for its withdrawal from widespread clinical use.
*   **Other Reactions:** General fatigue, muscle weakness, and occasional allergic manifestations.

### Easy-to-Remember Mnemonic
To remember the core features of Levamisole, use the mnemonic **LEVA**:
*   **L** - **L**-type nicotinic acetylcholine receptor agonist (causes spastic paralysis).
*   **E** - **E**xpels worms alive (does not kill ova).
*   **V** - **V**ery effective for *Ascaris lumbricoides*.
*   **A** - **A**granulocytosis (major life-threatening toxicity with prolonged use).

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
