---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Adrenergic Drugs
up: 102
---

# Phentolamine

### Classification & Chemistry
*   Phentolamine is an imidazoline derivative.
*   It acts as a **reversible, nonselective alpha-adrenergic antagonist** (competitively blocks both alpha-1 receptors and alpha-2 receptors).

### Mechanism of Action
*   **Vascular Effects**: It competitively blocks alpha-adrenergic receptors on the vascular smooth muscle, causing a progressive decrease in [[peripheral resistance]]. The *venodilatation* effect predominates over *arteriolar dilatation*.
*   **Cardiac Effects**: Because it is a nonselective blocker, it antagonizes presynaptic alpha-2 receptors, which leads to an enhanced release of [[norepinephrine]] from cardiac sympathetic nerves. This mechanism, combined with a reflex response to lowered [[blood pressure]], causes severe **reflex tachycardia** and increased [[cardiac output]]. 
*   **Other Receptor Actions**: Phentolamine can also block [[Serotonin#Serotonin Receptors|serotonin receptors]] (5-HT receptors) and potassium channels, and it triggers the release of [[histamine]] from mast cells.

### Pharmacokinetics
*   **Onset and Duration**: It is a rapidly acting drug with a very brief duration of action, typically lasting only a few minutes.
*   **Administration**: It is primarily given via intravenous injection (IV) or by local tissue infiltration. The standard IV dose is 5 mg. Rapid IV infusions should be avoided due to the risk of severe [[Postural Hypotension|hypotension]].

### Therapeutic Uses (Indications)

| Clinical Indication | Description & Rationale |
| :--- | :--- |
| **[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]** | Used for the short-term control of [[Systemic hypertension\|hypertension]] and intraoperative management of this catecholamine-secreting tumor. It was historically used in the **Phentolamine test** for diagnosis (injecting 5 mg IV over 1 min; a fall in blood pressure > 35 mm Hg systolic or > 25 mm Hg diastolic is a positive sign), though this test is no longer considered highly reliable. |
| **Hypertensive Crisis** | Highly effective in rapidly controlling severe blood pressure spikes, particularly those due to **clonidine withdrawal** or the **cheese reaction** (a hypertensive crisis triggered by an interaction between dietary tyramine and MAO inhibitors). |
| **Extravasation Management** | It is the most suitable alpha blocker for local infiltration to counteract intense vasoconstriction and prevent ischemic necrosis and tissue sloughing when norepinephrine or [[Dopamine Precursor - Levodopa\|dopamine]] inadvertently leak into surrounding tissues during IV infusions. |
| **Local Anesthesia Reversal** | FDA-approved to reverse or limit the duration of soft tissue local anesthesia. It achieves this by antagonizing the alpha receptor-induced vasoconstriction caused by sympathomimetics (like [[epinephrine]]) that are added to prolong the anesthetic's effect. |
| **[[Erectile Dysfunction]]** | Can be administered directly into the corpora cavernosa via intracavernosal injection, sometimes combined with papaverine (known as PIPE therapy), to induce penile erection. However, this is less preferred today due to the inconvenience of the route and potential complications. |
| **Bowel Pseudo-obstruction** | May be useful in relieving pseudo-obstruction of the bowel occurring in patients with pheochromocytoma. |

### Adverse Effects
*   **Cardiovascular toxicity**: The major adverse effect is **severe hypotension** (especially postural hypotension). The resulting **reflex tachycardia** can be alarming and may precipitate [[cardiac arrhythmias]] and ischemic cardiac events, including [[Myocardial Infarction)|myocardial infarction]].
*   **Gastrointestinal**: It stimulates gastrointestinal smooth muscle (an effect that can be antagonized by [[atropine]]) and enhances gastric acid secretion, partly due to its ability to release histamine.
*   **Genitourinary**: Can cause reversible inhibition of [[ejaculation]] due to impaired smooth muscle contraction in the vas deferens and ejaculatory ducts.

### Contraindications & Precautions
*   **[[Peptic Ulcer Disease]]**: Should be used with extreme caution in patients with a history of peptic ulcer because it stimulates gastric acid secretion.
*   **Coronary Artery Disease**: Use with caution due to the high risk of inducing severe [[tachycardia]] and myocardial ischemia.

***

**Mnemonic to remember Phentolamine indications: "P-H-E-N-T"**
*   **P**heochromocytoma (diagnosis and intraoperative management)
*   **H**ypertensive crisis (cheese reaction, clonidine withdrawal)
*   **E**xtravasation of catecholamines (local infiltration to prevent necrosis)
*   **N**umbness reversal (reversal of soft tissue local anesthesia)
*   **T**umescence (intracavernosal injection for erectile dysfunction)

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
