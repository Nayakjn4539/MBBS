---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 790
---

# Anticholinergics as Antiemetics

Anticholinergic drugs are a fundamental class of medications utilized primarily in the management of specific types of emesis, particularly those triggered by vestibular pathways. They act as antiemetic agents by antagonizing cholinergic transmission in the central nervous system. 

#### Mechanism of Action
The antiemetic efficacy of anticholinergic agents relies on their ability to block specific neural pathways associated with the emetic response:
*   **Receptor Antagonism:** They act as competitive antagonists at [[muscarinic receptors]] (specifically M1 receptors).
*   **Site of Action:** They block cholinergic nerve impulse transmission from the [[vestibular apparatus]] of the [[inner ear]] to the vomiting center located in the medulla oblongata. 
*   They also block signaling within the [[nucleus of the solitary tract]] (NTS) and the chemoreceptor trigger zone (CTZ).

> [!warning] Diagram Alert
> flowchart showing the pathway from the vestibular apparatus in the inner ear to the vomiting center in the medulla, illustrating the blockade of muscarinic receptors by anticholinergic drugs

#### Key Drug: Scopolamine (Hyoscine)
[[Scopolamine]], also known internationally as hyoscine, is the prototype and most commonly prescribed muscarinic receptor antagonist for the prevention of emesis. 

**Pharmacokinetics & Administration**
*   **Formulation:** While it can be administered via injection (as a hydrobromide salt), it is most widely used as a transdermal patch (free base form).
*   **Dosage:** The transdermal patch typically delivers **1.5 mg over 3 days** (72 hours). 
*   **Application:** It is applied directly to the hairless skin behind the ear (postauricular region). 
*   **Timing:** Because of its slow absorption and onset, the patch should be applied well in advance of the emetic stimulus (e.g., the night before travel or 4-5 hours prior to a journey).

#### Clinical Indications
Anticholinergic agents are highly specific in their therapeutic utility. They are not broad-spectrum antiemetics.

1.  **[[Motion Sickness]]:** They are the gold standard for the prevention and treatment of motion sickness (kinetosis). 
2.  **Inner Ear Disease:** Highly effective in managing [[vertigo]] and nausea associated with labyrinthine disorders.
3.  **Postoperative Nausea and Vomiting (PONV):** Used as an adjunct to prevent nausea and vomiting in the first 24 hours following general anesthesia and surgical procedures. 

*Clinical Pearl:* Anticholinergic drugs have **no role** and are completely ineffective in the management of chemotherapy-induced nausea and vomiting (Antiemetic). 

#### Related Antiemetics with Anticholinergic Properties
Several first-generation antihistamines (H1 antagonists) possess significant anticholinergic effects that contribute heavily to their antiemetic profile against motion sickness and PONV. 
*   [[Diphenhydramine]]
*   [[Promethazine]]
*   Cyclizine
*   Meclizine

#### Adverse Effects
The side effect profile of scopolamine is classically anticholinergic. Use of the transdermal patch limits the severity of these effects compared to systemic administration, but they still frequently occur:

| System | Adverse Effect | Description |
| :--- | :--- | :--- |
| **Gastrointestinal** | [[Xerostomia]] | Severe dry mouth is the most common complaint. |
| **Ocular** | Blurred vision | Due to loss of accommodation (cycloplegia) and pupillary dilation (mydriasis). |
| **Neurological** | Drowsiness | [[Sedation]], headache, and occasionally amnesia or confusion (especially in the elderly). |
| **Renal/Urinary** | [[Urinary retention]] | Difficulty emptying the bladder; use with caution in patients with [[benign prostatic hyperplasia]] ([[Geriatric Health Problems\|BPH]]). |
| **Cardiovascular** | Palpitations | Can cause [[tachycardia]] or awareness of heartbeat. |

> **Mnemonic for Anticholinergic Side Effects:**
> Remember the classic "ABCDs" of Anticholinergics!
> *   **A**gitation & **A**mnesia (Sedation/Drowsiness)
> *   **B**lurred vision
> *   **C**onstipation & **C**ardiac palpitations
> *   **D**ry mouth & **D**elayed urination (Retention)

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
