---
status: pending
tags: []
subject: Psychiatry
topic: Depressive Disorders
up: 28
---

# Veraguth's Sign

# Veraguth's Sign in Depressive Disorders

## Overview of Objective Signs in Depression
While major depressive disorder is primarily diagnosed based on subjective symptoms like pervasive low mood, anhedonia, and vegetative shifts, there are several *objective physical signs* that a keen clinician can observe during a psychiatric evaluation. Among these are the classic facial expressions of melancholia and psychological agony, which were historically described and studied by Charles Darwin and the Swiss neurologist Otto Veraguth. 

## Clinical Presentation
Veraguth's sign is a distinct, observable facial feature that indicates severe, often melancholic, depression. It is frequently seen alongside another classic facial presentation known as the Omega sign. 

### The Classic Facial Folds
1. **Veraguth's Fold:** This is specifically characterized by the appearance of *triangular or diagonal folds in the upper eyelid*. The inner angle of the upper eyelid is drawn obliquely upward and backward, creating a tent-like or triangular shape that conveys a deep sense of sadness.
2. **Omega Sign:** Frequently co-occurring with Veraguth's fold, this presents as an *Omega-shaped (Ω) fold or wrinkling at the root of the nose*, directly between the eyebrows. 

## Pathophysiology and Muscular Mechanism
These objective facial signs are typically not voluntarily produced. Instead, they are the result of sustained, involuntary muscle contraction triggered by severe psychological distress and neurovegetative tension.

* **Corrugator Supercilii Muscle:** The involuntary and sustained contraction of this muscle draws the eyebrows downward and medially, which directly contributes to the vertical wrinkles of the glabella and the classic Omega sign.
* **Palpebral and Procerus Muscles:** The abnormal tension and contraction of the palpebral muscles, alongside the procerus muscle, pull the medial portion of the upper eyelid inward and upward, creating the characteristic triangular or diagonal fold that defines Veraguth's sign.

## Mnemonic for Easy Recall

**Mnemonic: V-O-C-P (Very Obviously Crying Patient)**
* **V** = **V**eraguth's Sign (Triangular fold in the upper eyelid)
* **O** = **O**mega Sign (Fold at the root of the nose)
* **C** = **C**orrugator muscle contraction
* **P** = **P**rocerus and **P**alpebral muscle involvement

## Summary Table: Objective Facial Signs of Depression

| Sign Name | Anatomical Location | Characteristic Appearance | Underlying Musculature Involved |
| :--- | :--- | :--- | :--- |
| **Veraguth's Sign** | Upper eyelid | <ul><li>Triangular or diagonal folds</li><li>Inner angle of the eyelid pulled upward and backward</li></ul> | <ul><li>Palpebral muscles</li><li>Procerus muscle</li></ul> |
| **Omega Sign** | Root of the nose (Glabella) | <ul><li>Omega-shaped (Ω) wrinkling between the eyebrows</li></ul> | <ul><li>Corrugator muscles</li></ul> |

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
