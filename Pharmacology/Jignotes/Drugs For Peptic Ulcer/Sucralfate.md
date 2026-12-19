---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 781
---

# Sucralfate

Sucralfate is a highly effective mucosal protective agent utilized primarily in the management of [[peptic ulcer disease]] and various other gastrointestinal mucosal disorders. Unlike acid-suppressing drugs, it works by reinforcing the natural defenses of the gastric mucosa and accelerating the healing process, specifically for [[duodenal ulcers]].

> [!warning] Diagram Alert
> mechanism of action of sucralfate coating a gastric ulcer in an acidic environment

#### Mechanism of Action

- **Acid Activation:** Sucralfate requires an acidic environment (low pH) for its activation.
- **Physical Barrier:** Once activated by gastric acid, it forms a protective coating over the necrotic mucosal tissue of the ulcer base, shielding it from further damage by acid, pepsin, and bile salts.

#### Clinical Indications and Dosing

Sucralfate has a variety of specialized indications beyond standard peptic ulcer treatment.

| Clinical Indication                                                 | Dosage and Route                                  | Key Clinical Notes                                                                                       |
| :------------------------------------------------------------------ | :------------------------------------------------ | :------------------------------------------------------------------------------------------------------- |
| **[[Gastro-oesophageal reflux Disease\|Gastroesophageal Reflux Disease]] (GERD) in Pregnancy** | 1 g three times daily (Orally)                    | Considered a safe, first-line option for conservative progression of treatment in pregnant women. |
| **Stress Ulcers (Prophylaxis)**                                 | 1 g four to six times daily (Orally, max 14 days) | Given to critically ill patients in the ICU to prevent gastrointestinal hemorrhage.               |
| **Radiation-induced Enteropathy**                               | 500 mg twice daily (Orally)                       | Used in patients receiving pelvic [[radiation therapy]].                                             |
| **Chronic Radiation-induced Proctitis**                         | Administered as a rectal enema                | Targets localized mucosal damage in the rectum.                                                      |
| **Other Uses**                                                      | Varies                                            | Can be utilized for aphthous ulcers and bile reflux gastropathy.                             |

#### Advantages in the Intensive Care Unit (ICU)

In the context of stress-related ulcers among critically ill or trauma patients, sucralfate offers a unique prophylactic advantage.

- Unlike [[proton pump inhibitors]] (PPIs) and [[H2 receptor antagonists]] which raise the gastric pH, sucralfate does not significantly alter gastric acidity.
- Because the stomach remains acidic, it prevents gastric colonization by bacteria, thereby providing prophylaxis against bleeding _without_ increasing the risk of [[aspiration pneumonia]].

#### Administration Guidelines and Drug Interactions

Because sucralfate heavily relies on gastric acid for its physical activation and can coat the stomach lining, strict timing is required when administering it alongside food and other medications.

1.  **Relation to Meals:** It must be taken on an empty stomach, exactly 1 hour before meals.
2.  **Relation to Antacids:** Antacids raise gastric pH and will prevent the activation of sucralfate. They must be completely avoided within 30 minutes of a sucralfate dose.
3.  **Relation to Other Drugs:** Due to its thick coating action, it can impair the absorption of other medications. Other oral drugs should be administered at least 2 hours before taking sucralfate.

#### Mnemonic for Sucralfate

To easily remember the key testing points of Sucralfate, use the mnemonic **COATS**:

- **C** - **C**oats the gastric mucosa and duodenal ulcers.
- **O** - **O**n an empty stomach (take 1 hour before meals).
- **A** - **A**cid is required for activation (avoid antacids within 30 mins).
- **T** - **T**wo hours prior is when you must give other drugs.
- **S** - **S**tress ulcer prophylaxis with low risk of aspiration pneumonia.

---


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
