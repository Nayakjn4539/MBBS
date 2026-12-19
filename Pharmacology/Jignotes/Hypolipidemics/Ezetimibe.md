---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 746
---

# Ezetimibe

Ezetimibe is a prominent hypolipidemic drug that distinctively acts by localizing in the small intestine to prevent the absorption of [[cholesterol]]. It is frequently used either as a standalone therapy for milder lipid derangements or as a synergistic add-on to statins to achieve aggressive lipid-lowering goals.

#### Mechanism of Action
*   **Target Site:** Brush border of the small intestine.
*   **Action:** It selectively inhibits the intestinal absorption of dietary and biliary cholesterol. 
*   **Net Effect:** This reduction in cholesterol delivery to the liver leads to an upregulation of hepatic LDL receptors, subsequently increasing the clearance of [[Low Density Lipoprotein|LDL-C]] (low-density lipoprotein cholesterol) from the blood and lowering plasma cholesterol levels.

> [!warning] Diagram Alert
> Flowchart demonstrating the site of action of ezetimibe at the intestinal brush border blocking cholesterol absorption, leading to reduced hepatic cholesterol stores and increased clearance of LDL from the blood

#### Pharmacokinetics
The pharmacokinetic profile of Ezetimibe makes it suitable for convenient, once-daily dosing:
*   **Metabolism:** Readily absorbed and undergoes extensive glucuronide conjugation in the liver and intestine.
*   **Circulation:** Experiences significant [[enterohepatic circulation]], allowing it to be repeatedly delivered back to the intestine (its site of action).
*   **Excretion:** Largely excreted through the gut via feces.
*   **Half-life:** It possesses a correspondingly long half-life.

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Metabolic Pathway** | glucuronide conjugation |
| **Special Property** | Prominent enterohepatic circulation |
| **Primary Excretion Route** | Fecal/Gut |
| **Standard Dose** | 10 mg once daily |

#### Clinical Uses & Indications
Ezetimibe is a versatile tool in the management of [[Hyperlipidemia|dyslipidemia]]:

1.  **Monotherapy:** Useful in patients with mild hypercholesterolaemia who are intolerant to statins or where statins are contraindicated.
2.  **Combination Therapy:** Extensively used as an add-on therapy with a low dose of statins (HMG-CoA reductase inhibitors). This is particularly beneficial for patients who have not achieved an adequate response with statin monotherapy or to minimize dose-dependent statin toxicities.
3.  **Special Conditions:** It is specifically indicated for patients suffering from phytosterolaemia (a rare genetic disorder causing increased absorption of plant sterols). It is also utilized alongside maximally tolerated statins and PCSK9 inhibitors for severe genetic conditions like homozygous familial hypercholesterolemia.

| Indication | Therapeutic Role |
| :--- | :--- |
| **Mild Hypercholesterolaemia** | Monotherapy (10 mg OD) |
| **Refractory Hypercholesterolaemia** | Combination therapy with statins |
| **Phytosterolaemia** | Targeted primary therapy |

#### Adverse Effects
Ezetimibe is generally very well tolerated, but the following adverse effects can occasionally be observed:
*   **Hepatic Effects:** Can cause reversible hepatic dysfunction (elevation of liver transaminases), especially when combined with statins. 
*   **Musculoskeletal Effects:** May occasionally induce myositis (muscle inflammation and pain).

#### Easy to Remember Mnemonic: EZETIMIBE
To quickly recall the high-yield facts about Ezetimibe for your exams, remember the name itself:

*   **E** - **E**nterohepatic circulation
*   **Z** - **Z**eroes out cholesterol absorption (Small intestine)
*   **E** - **E**xcreted mainly through the gut/feces
*   **T** - **T**en mg (10 mg) once daily dosing
*   **I** - **I**ndicated for mild hypercholesterolaemia & phytosterolaemia
*   **M** - **M**yositis risk (muscle pain/inflammation)
*   **I** - **I**deal combination with statins
*   **B** - **B**ile (Glucuronide conjugation)
*   **E** - **E**levated liver enzymes (Reversible hepatic dysfunction)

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
