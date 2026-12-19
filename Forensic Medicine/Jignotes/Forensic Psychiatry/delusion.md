---
status: pending
tags: []
subject: Forensic Medicine
topic: Forensic Psychiatry
up: 175
---
# Delusion
A **Delusion** is defined as a fixed, false belief which is not a fact and continues to persist even after the falsity is clearly demonstrated to the patient. It is a disorder of **thought content**.

**Key Characteristics:**
*   It is not amenable to logic or reasoning.
*   It is not shared by others of the same social, cultural, or educational background.
*   The patient holds the belief with absolute conviction.

### **Classification/Types of Delusions**
Delusions are varied and can be classified based on their content. The most common types encountered in forensic practice are:

| **Type of Delusion** | **Description** | **Clinical Significance** |
| :--- | :--- | :--- |
| **Delusion of Grandeur (Exaltation)** | The person imagines themselves to be very rich, powerful, God, or a person of high rank, while they might actually be a pauper. | Common in **Mania**, General Paresis of Insane (GPI). |
| **Delusion of Persecution** | The person believes they are being harassed, cheated, poisoned, or conspired against by others. | Most common type in **Paranoid Schizophrenia**. High risk of homicide (acting in "self-defense" against imagined enemies). |
| **Delusion of Reference** | The person believes that people, objects, or events refer to them specifically. *Example: Newsreader on TV is talking directly about them.* | Common in Schizophrenia. |
| **Delusion of Influence (Control)** | The person imagines their thoughts, feelings, and actions are being controlled by external forces like radio waves, hypnotism, telepathy, or aliens. | Included in **Schneider's First Rank Symptoms**. |
| **Delusion of Infidelity (Jealousy)** | The person firmly believes their spouse/partner is unfaithful without any proof (Othello Syndrome). | Common in **Alcoholism** and organic psychosis. High risk of spousal homicide. |
| **Delusion of Self-Reproach** | The person blames themselves for past failures, sins, or misdeeds which are often trivial or non-existent. | Common in severe **Depression**. Risk of suicide. |
| **Delusion of Nihilism** | The person declares that they do not exist, their organs are missing, or the world has ended (Cotard’s Syndrome). | Seen in severe depressive psychosis. |
| **Hypochondriacal Delusion** | The person believes there is something wrong with their body (e.g., rotting intestines) despite medical evidence to the contrary. | Seen in depression and schizophrenia. |

### **Association with Mental Disorders**
Delusions are the hallmark of **Psychosis**. They are commonly seen in:
1.  **[[Schizophrenia]]:** Especially paranoid type (persecution, reference, control).
2.  **Affective Disorders:** Mania (grandeur) and Depression (nihilism, guilt).
3.  **Organic Brain Syndromes:** Such as **Delirium** (often transient) and Dementia.
4.  **Drug Intoxication:** Chronic use of Amphetamines, Cocaine, Cannabis.

---

### **Medicolegal Aspects**
**1. Criminal Responsibility (McNaughten's Rule / Section 84 IPC)**
*   The mere presence of a delusion does not automatically exempt a person from criminal liability.
*   **Legal Test:** Under Section 84 IPC (India), the defense must prove that **at the time of committing the act**, the accused, by reason of unsoundness of mind, was incapable of knowing the nature of the act or that what he was doing was either wrong or contrary to law.
*   **Partial Delusion:** If a person suffers from a specific delusion (e.g., persecution) but is otherwise sane in other aspects, they are judged as if the facts of their delusion were true.
    *   *Example:* If A kills B under the delusion that B was about to kill him immediately, A is protected (Self-defense). If A kills B under the delusion that B damaged his reputation, A is **not** protected (Revenge is illegal even if the injury was real).

**2. Civil Responsibility**
*   **[[Testamentary Capacity]] (Making a Will):** A person with a delusion can make a valid will **IF** the delusion does not influence the disposal of the property or affect the specific persons involved in the will.
*   **Marriage:** A marriage can be declared null and void if one party was suffering from a mental disorder (including delusions) that rendered them unfit for marriage or procreation at the time of marriage.
*   **Contracts:** Contracts entered into during a lucid interval are valid.

**3. Admission to Psychiatric Hospital**
*   If the delusion makes the person dangerous to themselves (suicidal) or others (homicidal), they may require admission under the **Mental Health Act**.

---

### **Mnemonics**
**To remember the types of Delusions:**
**"Grand Pa RIPS IN Hell"**
*   **Grand:** **Grandeur**
*   **Pa:** **Persecution** (Paranoid)
*   **R:** **Reference**
*   **I:** **Influence** (Control) / **Infidelity**
*   **P:** **Poverty** (often with self-reproach)
*   **S:** **Somatic** (Hypochondriacal)
*   **I:** **Infidelity**
*   **N:** **Nihilistic**
*   **Hell:** (Just to complete the sentence, represents the distress caused!)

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
