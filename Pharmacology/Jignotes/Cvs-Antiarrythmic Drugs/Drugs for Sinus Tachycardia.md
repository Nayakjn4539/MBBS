---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 602
---

# Drugs for Sinus Tachycardia

### Management Principles of [[Abnormal Sinus Rhythms#Sinus Tachycardia|Sinus Tachycardia]]

The fundamental approach to managing sinus tachycardia is to identify and treat the underlying root cause rather than immediately initiating direct antiarrhythmic therapy.

- **Common Causes**: Conditions such as increased sympathetic tone, [[fever]], and [[thyrotoxicosis]] frequently provoke this arrhythmia.
- **Therapeutic Rule**: Pharmacological intervention is generally reserved for cases where the [[tachycardia]] is severe, highly symptomatic, or when the underlying pathology cannot be rapidly corrected.

### Pharmacological Therapy

When specific antiarrhythmic drugs are warranted to control the heart rate, the following classes are utilized:

#### 1. Class II Antiarrhythmic Drugs (Beta Blockers)

- **Primary Choice**: Propranolol is considered the primary drug of choice for severe and symptomatic sinus tachycardia.
- **Mechanism**: Functions by blocking beta-adrenergic receptors, thereby reducing the stimulatory effects of elevated sympathetic tone on the SA node.
- **Clinical Utility**: Highly effective when the elevated heart rate is driven by conditions like thyrotoxicosis or excessive sympathetic activation.

#### 2. Class IV Antiarrhythmic Drugs ([[Calcium Channel Blockers]])

- **Alternative Option**: Non-dihydropyridine calcium channel blockers are also classified as therapeutic options for the management of sinus tachycardia when beta blockers are contraindicated or poorly tolerated.

#### 3. Novel and Specific Agents

- **[[Ivabradine]]**
  - **Mechanism**: Selectively blocks the hyperpolarization-activated "funny" channels (If current mediated by Na+ and K+ ions), directly inhibiting the SA node to lower the heart rate.
  - **Clinical Utility**: Used off-label specifically for the management of Inappropriate Sinus Tachycardia and Postural Tachycardia Syndrome (POTS).

> [!warning] Diagram Alert
> flowchart illustrating the diagnostic and treatment algorithm for sinus tachycardia, prioritizing the resolution of underlying causes before progressing to pharmacological rate control using beta blockers, calcium channel blockers, or Ivabradine

### Summary of Drug Therapy

| Arrhythmia                              | Drug Class               | Drug of Choice  | Important Comments                                                               |
| :-------------------------------------- | :----------------------- | :-------------- | :------------------------------------------------------------------------------- |
| **Sinus tachycardia**               | Class II, Class IV       | Propranolol | Always address the underlying cause first; use drugs primarily if severe. |
| **Inappropriate Sinus Tachycardia** | HCN channel blockers | Ivabradine  | Used off-label; specifically targets the SA node pacemaker current.      |

_Mnemonic to remember the drug options for severe or refractory Sinus Tachycardia:_
**"P.I.C. the Right Rate"**

- **P**ropranolol (Class II - First line for severe cases)
- **I**vabradine (For Inappropriate Sinus Tachycardia)
- **C**alcium Channel Blockers (Class IV - Alternative therapy)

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
