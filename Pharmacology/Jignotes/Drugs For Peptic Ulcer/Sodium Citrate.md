---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 774
---

# Sodium Citrate

### Sodium Citrate in [[Peptic Ulcer Disease]]

#### Classification
* **Category:** Antacids
* **Subcategory:** Systemic antacids.
* **Other drugs in this subcategory:** [[Sodium bicarbonate]].

#### Mechanism of Action
* **Acid Neutralization:** Sodium citrate acts as a weak base that chemically neutralizes preformed gastric acid (HCl) in the stomach. 
* **Mucosal Protection:** By neutralizing the acid, it reduces the overall acidity of the gastric juice, raising the gastric pH. This decrease in acidity also limits the activation of pepsinogen to [[pepsin]], effectively protecting the gastric mucosa and the ulcer base from further autodigestion.

> [!warning] Diagram Alert
> Flowchart demonstrating the chemical neutralization of gastric acid by systemic antacids and the subsequent systemic absorption of byproducts

#### Pharmacokinetics
* **Absorption:** Unlike nonsystemic antacids (such as [[aluminium hydroxide]], [[magnesium hydroxide]], or [[calcium carbonate]]), sodium citrate is absorbed systemically into the bloodstream from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 

#### Clinical Uses
* **Short-term Management:** Used primarily for short periods to provide rapid, symptomatic relief of hyperacidity and peptic ulcer disease.
* **Substitute Agent:** It can be effectively used in place of sodium bicarbonate for acid neutralization and systemic alkalinization.
* **Poisoning/Overdose:** It is also indicated to alkalinize the urine in the management of poisoning due to acidic drugs (e.g., [[Aspirin (Acetyl Salicylic Acid)|salicylates]], [[barbiturates]]).

#### Adverse Effects and Contraindications
Because it belongs to the group of systemic antacids, sodium citrate shares specific risks that distinguish it from local antacid therapies:
* **[[Metabolic Alkalosis]]:** Due to its complete systemic absorption, prolonged use or large doses can disrupt the body's acid-base balance, leading to transient metabolic alkalosis.
* **Sodium Load:** It delivers a significant amount of [[sodium]] to the system. Therefore, it is generally contraindicated or requires extreme caution in patients with [[Systemic hypertension\|hypertension]], [[Heart failure|congestive heart failure]], renal dysfunction, or those on a sodium-restricted diet.

#### Comparison: Systemic vs. Nonsystemic Antacids

| Feature | Systemic Antacids (Sodium citrate, Sodium bicarbonate) | Nonsystemic Antacids (Aluminium hydroxide, Magnesium hydroxide) |
| :--- | :--- | :--- |
| **Systemic Absorption** | Highly absorbed into the systemic circulation. | Poorly absorbed; act locally within the gastrointestinal tract. |
| **Risk of Alkalosis** | High risk of metabolic alkalosis. | Minimal to no risk of systemic alkalosis. |
| **Duration of Use** | Strictly for short-term symptomatic relief. | Preferred for longer-term management of peptic ulcer disease. |
| **Major Side Effects** | Sodium load (caution in cardiovascular conditions). | Bowel habit changes ([[Epidemiology & control of acute diarrheal disease\|diarrhea]] with magnesium, [[constipation]] with aluminium). |

#### Mnemonic for Systemic Antacids
**"SS"**
* **S**ystemic Antacids = **S**odium-based (**S**odium citrate & **S**odium bicarbonate)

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
