---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1197
---

# Amoebicides for extraintestinal Amoebiasis

### Extraintestinal Amoebicides (Tissue Amoebicides)

Extraintestinal amoebiasis occurs when *Entamoeba histolytica* trophozoites invade beyond the intestinal mucosa, most commonly disseminating via the portal circulation to cause an [[amoebic liver abscess]], or less commonly affecting the lungs, brain, or skin. Drugs used for this condition are broadly classified as **Systemic Amoebicides** or **Mixed Amoebicides**. 

These drugs achieve high concentrations in the blood and tissue but are highly absorbed in the upper gastrointestinal tract, leaving insufficient concentrations in the colonic lumen. Therefore, treatment of extraintestinal amoebiasis **must always** be followed by a luminal amoebicide (like [[Dilozanide furoate#Diloxanide Furoate|diloxanide furoate]] or [[paromomycin]]) to eradicate surviving cysts in the bowel and prevent relapse.

> [!warning] Diagram Alert
> Life cycle of Entamoeba histolytica highlighting the sites of action for tissue versus luminal amoebicides

#### 1. Nitroimidazoles (Mixed Amoebicides)
These agents are highly effective against both systemic and luminal forms of the disease, though their luminal concentrations are typically too low for monotherapy. They are the **drugs of choice** for invasive amoebic infections.
*   **Examples:** [[Metronidazole]], [[Tinidazole]], [[Secnidazole]], [[Ornidazole]], [[Satranidazole]].
*   **Mechanism of Action:** These are prodrugs. Within anaerobic organisms, the nitro group is reduced by the enzyme pyruvate ferredoxin oxidoreductase (PFOR) into highly reactive cytotoxic intermediates. These intermediates disrupt the DNA of the trophozoites, causing strand breakage and cell death.
*   **Pharmacokinetics:** Readily absorbed orally, widely distributed throughout body tissues, and penetrate well into the [[cerebrospinal fluid]] (CSF) and hepatic abscesses. Metabolized via hepatic oxidation (CYP450) and glucuronidation.
*   **Adverse Effects:** 
    *   Metallic taste in the mouth (very common).
    *   Gastrointestinal upset (nausea, anorexia, abdominal pain).
    *   Neurological side effects at high doses (headache, dizziness, peripheral neuropathy).
    *   Disulfiram-like reaction (flushing, tachycardia, severe nausea) if taken with alcohol.

#### 2. 4-Aminoquinolines
*   **Example:** [[Chloroquine]]
*   **Role in Amoebiasis:** It is uniquely utilized for hepatic amoebiasis (such as amoebic liver abscess) and is highly effective at killing trophozoites specifically in the liver. 
*   **Pharmacokinetics:** Chloroquine is completely absorbed from the upper intestine and concentrates heavily in the liver parenchyma. Because it is completely absorbed early in the gut, it does not reach the lower bowel and is absolutely ineffective against luminal cysts or intestinal dysentery.
*   **Clinical Application:** Generally reserved as an alternative therapy for amoebic liver abscess when patients do not respond to or cannot tolerate metronidazole.
*   **Adverse Effects:** Bull's eye maculopathy (retinopathy) with long-term use, gastrointestinal distress, pruritus.

#### 3. Emetine Alkaloids
These are potent but highly toxic systemically acting amoebicides derived from ipecac.
*   **Examples:** [[Emetine]], [[Dehydroemetine]] (DHE)
*   **Role in Amoebiasis:** Highly effective tissue amoebicides that directly kill trophozoites in the liver and intestinal wall. They are now rarely used due to significant safety concerns but may be considered in severe, refractory cases.
*   **Dehydroemetine vs. Emetine:** Dehydroemetine is preferred over emetine because it is less cumulative and exhibits slightly less cardiotoxicity.
*   **Adverse Effects & Precautions:**
    *   Severe cardiotoxicity (arrhythmias, congestive heart failure, ECG changes).
    *   Severe muscle weakness and injection site pain.
    *   *Warning:* Therapy should strictly **never exceed 10 days** to avoid cumulative, lethal toxicity.

### Standard Treatment Regimens for Extraintestinal Amoebiasis

| Condition | Primary Regimen | Alternative/Refractory Regimen |
| :--- | :--- | :--- |
| **Amoebic liver abscess** | Metronidazole (or Tinidazole) for 7-10 days **PLUS** a luminal amoebicide (e.g., Iodoquinol, Paromomycin) | Chloroquine added to the regimen, OR Dehydroemetine (rarely used). Consider aspiration if large/risk of rupture. |
| **Severe Amoebic Dysentery** | Metronidazole **PLUS** a luminal amoebicide | Intravenous Metronidazole if oral intake is poorly tolerated. |

*Note: Asymptomatic cyst passers should ONLY receive a luminal amoebicide, as tissue amoebicides are ineffective and expose the patient to unnecessary toxicity.*

#### 🧠 **Mnemonic for Tissue Amoebicides**
To remember the drugs used for Deep/Tissue Amoebic infections:
**M**edical **D**octors **C**ure **E**xtraintestinal **T**racts
*   **M** = Metronidazole
*   **D** = Dehydroemetine
*   **C** = Chloroquine (Liver only)
*   **E** = Emetine
*   **T** = Tinidazole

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
