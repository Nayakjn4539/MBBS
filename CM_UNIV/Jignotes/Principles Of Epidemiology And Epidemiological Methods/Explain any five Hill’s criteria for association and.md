---
status: Exam
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 46
---

# Explain any five Hill’s criteria for association and

# Hill's Criteria of Causal Association

In epidemiology, establishing whether an observed association between an exposure (risk factor) and a disease is truly **causal** is one of the most critical tasks. An association simply means that two events occur together more frequently than expected by chance; however, **association does not prove causation**.

To bridge this gap, Sir Austin Bradford Hill proposed a set of epidemiological criteria (analogous to Koch's postulates in microbiology) to systematically evaluate the likelihood of a causal relationship.

---

## 1. The Association-Causation Continuum

Before applying Hill's criteria, we must classify the observed association into one of three categories:

### A. Spurious Association

The observed association is artificial (not real) and usually arises due to selection bias or improper comparison groups.
- _Classic Example:_ A UK study showed that perinatal mortality rates were significantly higher in hospital births (\(27.8\) per 1000) than in home births (\(5.4\) per 1000). This association is **spurious** because hospitals attract high-risk pregnancies, meaning like was not compared with like.

### B. Indirect Association

A statistical association exists between a factor and a disease, but only because a third, common factor (a **confounding variable**) is independently associated with both.

- _Classic Example:_ Living in high-altitude areas is associated with endemic goitre. However, the actual cause is not the altitude, but the environmental deficiency of iodine common in mountainous regions.

### C. Direct (Causal) Association

The association is real, and changes in the exposure directly lead to changes in the outcome. This can be:

1. **One-to-One Causal Relationship:** The factor is both _necessary_ and _sufficient_ to cause the disease (e.g., measles virus causing measles).
2. **Multifactorial Causation:** The disease is caused by multiple factors acting independently or synergistically (e.g., smoking, air pollution, and asbestos causing lung cancer).

[[diagram alert: Flowchart demonstrating the step-by-step transition from an observed statistical association, ruling out spurious and indirect confounders, to establishing true causality using Bradford Hill's Criteria]]

---

## 2. High-Yield Exam Mnemonic

To easily recall all nine of Bradford Hill's criteria during your exams, use this memorable and relevant mnemonic:

\[\underline{\textbf{"Tiny Students Struggle Constantly Because Community Doctors Rule Supreme"}}\]

|Letter|Mnemonic Word|Bradford Hill's Criterion|
|:-:|:--|:--|
|**T**|**T**iny|**T**emporality (Temporal Association)|
|**S**|**S**tudents|**S**trength of Association|
|**S**|**S**truggle|**S**pecificity of Association|
|**C**|**C**onstantly|**C**onsistency of Association|
|**B**|**B**ecause|**B**iological Plausibility|
|**C**|**C**ommunity|**C**oherence of Association|
|**D**|**D**octors|**D**ose-Response Relationship (Biological Gradient)|
|**R**|**R**ule|**R**eversibility (Cessation of Exposure)|
|**S**|**S**upreme|**S**tudy Design (Experimental Evidence)|

---

## 3. Detailed Breakdown of Hill's Criteria


---

## 4. Summary Table of Hill's Criteria

|Criterion|Key Epidemiological Definition|Exam Fact / Clinical Application|
|:--|:--|:--|
|**Temporality**|Cause must precede effect|**Most essential / Important**; best shown by Cohort|
|**Strength**|Large relative risk (RR) or odds ratio (OR)|High RR/OR rules out chance/confounding|
|**Specificity**|One-to-one factor-disease relationship|**Weakest / Most difficult** to establish|
|**Consistency**|Replication of findings in different studies|Replicated in \(>50\) case-control and \(9\) cohort studies|
|**Plausibility**|Physiologically or pathologically explainable|Carcinogens in tobacco smoke cause tissue changes|
|**Coherence**|Fits with historical and biological facts|Aligning male/female smoking trends with cancer incidence|
|**Dose-Response**|Progressive gradient of risk with more exposure|Heavy smokers have a higher risk than light smokers|
|**Reversibility**|Risk decreases upon removing exposure|Risk of lung cancer drops progressively after quitting|
|**Study Design**|Strength of evidence based on method quality|RCTs provide much stronger causal proof than ecological studies|

---

## 5. Clinical Relevance & Application

As future clinicians, understanding Hill's criteria is vital for **Evidence-Based Medicine (EBM)**. In practice, you will be bombarded with pharmaceutical claims asserting that "Drug X is associated with a \(40%\) reduction in disease mortality."

Using your knowledge of Hill's criteria, you must check:

- _Is there a proper comparison group?_
- _Did they use a strong study design (like an RCT) to minimize selection bias and confounding?_
- _Does the temporal sequence make sense, or is it a case of reverse causality?_

Only when these criteria are collectively satisfied can you confidently translate clinical study associations into your daily prescribing habits to optimize patient outcomes.

---

📊 I can generate an interactive quiz on epidemiology and study designs to help you test your recall of these high-yield exam concepts.---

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
