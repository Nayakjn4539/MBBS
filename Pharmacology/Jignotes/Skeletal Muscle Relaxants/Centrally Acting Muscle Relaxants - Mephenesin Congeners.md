---
status: pending
tags: []
subject: Pharmacology
topic: Skeletal Muscle Relaxants
up: 358
---

# Centrally Acting Muscle Relaxants - Mephenesin Congeners

**Overview**
[[Centrally acting muscle relaxants]] are drugs that reduce skeletal muscle tone by acting on the [[central nervous system]] (CNS) rather than directly on the neuromuscular junction or muscle fibres. They reduce [[decerebrate rigidity]], upper motor neurone spasticity, and hyperreflexia without causing loss of consciousness. All drugs in this category possess some degree of sedative properties.

**Mechanism of Action**
*   The primary site of action is the spinal internuncial neurone, which modulates the reflexes responsible for maintaining [[muscle tone]].
*   They selectively inhibit polysynaptic reflexes in the cerebrospinal axis while having little to no effect on monosynaptic reflexes.

---

### Mephenesin
[[Centrally Acting Muscle Relaxants - Mephenesin Congeners#Mephenesin|Mephenesin]] is the prototype drug of this class, historically known as an **internuncial neurone blocking agent**. 

*   **Clinical Status:** It is no longer used clinically for systemic administration due to its severe side effect profile.
*   **Adverse Effects:**
    *   **Oral administration:** Causes marked gastric irritation.
    *   **Intravenous (IV) administration:** Causes [[thrombophlebitis]], haemolysis, and a precipitous fall in [[blood pressure]].
*   **Current Use:** It is sometimes included in topical counterirritant ointments where its irritant property provides symptomatic relief.

---

### Mephenesin Congeners
To overcome the toxicity and side effects of mephenesin, several related compounds (congeners) were developed. These drugs are primarily used for acute muscle spasms caused by local trauma.

#### 1. Carisoprodol
*   **Pharmacology:** It possesses weak analgesic properties, antipyretic properties, and anticholinergic properties.
*   **Metabolism:** Its active metabolite is **meprobamate**, which acts as a CNS depressant.
*   **Adverse Effects:** [[Sedation]] is the most prominent side effect.

#### 2. Chlorzoxazone
*   **Pharmacology:** It is better tolerated and longer-acting compared to mephenesin.
*   **Clinical Use:** Frequently used for acute muscle spasms. It is very commonly formulated in fixed-dose combinations with NSAIDs (e.g., paracetamol, diclofenac) to treat rheumatic disorders associated with muscle spasm.

#### 3. Methocarbamol
*   **Pharmacology:** It is less sedative and longer-acting than mephenesin.
*   **Administration:** It can be administered orally for reflex muscle spasms and chronic neurological diseases. Unlike mephenesin, it can be injected intravenously or intramuscularly without producing thrombophlebitis and haemolysis.
*   **Clinical Use:** Utilized for orthopedic procedures and [[tetanus]].

#### 4. Chlormezanone
*   **Pharmacology:** It has additional antianxiety effects and hypnotic actions.
*   **Clinical Use:** Used for tension states associated with increased muscle tone.

---

### Therapeutic Uses of Mephenesin Congeners
*   **Acute muscle spasms:** Sprains, overstretching of a muscle, tearing of ligaments and tendons, dislocations, [[fibrositis]], and [[bursitis]].
*   **Painful Spasmodic Conditions:** [[Torticollis]], lumbago, backache, and neuralgias.
*   **Tension States:** Anxiety and tension often accompanied by increased muscle tone.

---

### General Adverse Effects
*   **Sedation and Drowsiness:** The most common and dose-limiting side effects across all centrally acting muscle relaxants.
*   **Mental confusion**, malaise, and light-headedness.
*   **Motor Impairment:** Weakness and ataxia.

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
