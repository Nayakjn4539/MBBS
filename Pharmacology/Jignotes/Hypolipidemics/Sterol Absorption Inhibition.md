---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 745
---

# Sterol Absorption Inhibition

### Mechanism of Action

- **Target Site**: [[Ezetimibe]] is the principal drug in the class of sterol absorption inhibitors. It acts primarily at the level of the small intestine.
- **Action**: It exerts its antihyperlipidemic effect by decreasing the absorption of [[cholesterol]] across the intestinal wall.
- By preventing the uptake of cholesterol, ezetimibe reduces the delivery of cholesterol to the liver, which subsequently helps in lowering circulating plasma levels of [[Low-Density Lipoproteins\|low-density lipoprotein]] ([[Low Density Lipoprotein|LDL-C]]).

> [!warning] Diagram Alert
> Flowchart demonstrating the site of action of ezetimibe at the intestinal brush border, blocking cholesterol absorption, leading to decreased hepatic cholesterol stores and subsequent lowering of serum LDL levels

### Pharmacokinetics

The pharmacokinetic profile of ezetimibe makes it suitable for convenient, once-daily administration.

- **Metabolism**: The drug undergoes extensive glucuronide conjugation into an active metabolite.
- **Circulation**: It undergoes significant [[enterohepatic circulation]], maintaining its concentration at the site of action.
- **Half-life**: Ezetimibe has a long plasma half-life, allowing for a standard dose of 10 mg taken once daily.
- **Excretion**: The drug and its metabolites are largely excreted through the gut via feces.

### Clinical Indications and Uses

Ezetimibe is utilized either alone or as an adjunct to other [[hypolipidemic drugs]] to achieve target lipid profiles.

- **Monotherapy**: It can be used alone in patients suffering from mild hypercholesterolaemia.
- **Combination Therapy**: Ezetimibe is most commonly used as an add-on therapy in combination with a low dose of statins (e.g., [[rosuvastatin]] or [[atorvastatin]]). This combination is highly effective for patients who have not achieved an adequate response with statin therapy alone.
- **Special Populations**: It is also indicated for the treatment of phytosterolaemia, a rare genetic disorder characterized by the over-absorption of plant sterols.

### Adverse Effects and Toxicity

Ezetimibe is generally well-tolerated by most patients. However, some adverse effects can occur, particularly when combined with other lipid-lowering agents:

- **Hepatic Effects**: It can occasionally cause reversible hepatic dysfunction. Liver function tests should be monitored, especially when co-administered with statins.
- **Musculoskeletal Effects**: There is a risk of developing myositis (muscle inflammation).

| Feature                 | Description                                                     |
| :---------------------- | :-------------------------------------------------------------- |
| **Drug Class**          | Sterol Absorption Inhibitors                                |
| **Prototype Drug**      | Ezetimibe                                                   |
| **Mechanism**           | Decreases cholesterol absorption in the small intestine |
| **Standard Dosing**     | 10 mg once daily                                                |
| **Metabolism**          | Glucuronide conjugation & enterohepatic circulation     |
| **Key Adverse Effects** | Reversible hepatic dysfunction, myositis                |

**Mnemonic to remember Ezetimibe's mechanism:**
_â€œ**EZE**timibe makes it **EASY** to **E**ject cholesterol from the **E**nterocytes.â€_ (Highlights its action in the gut/enterocytes to block absorption and excrete cholesterol).

---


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
