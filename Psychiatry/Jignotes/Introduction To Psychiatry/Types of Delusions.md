---
status: pending
tags: []
subject: Psychiatry
topic: Introduction To Psychiatry
up: 15
---

# Types of Delusions

# Types of Delusions in Psychiatry

A delusion is defined as a false, unshakable belief that is not amenable to reasoning and is entirely out of keeping with the patient's socio-cultural and educational background. Within clinical psychiatry, several distinct and named delusional syndromes exist. Below are detailed, exam-oriented notes covering the most frequently tested delusional disorders.

## 1. Capgras Syndrome (Delusion of Doubles)
**Concept:** A delusional misidentification syndrome in which the patient holds a fixed conviction that a familiar person (usually a close family member or spouse) has been replaced by an identical-looking impostor, double, or complete stranger.
*   **Also Known As:** *Illusion des sosies*.
*   **Clinical Presentation:** The patient recognizes the physical appearance of the person but lacks the emotional familiarity that normally accompanies seeing a loved one. This cognitive-emotional disconnect leads them to believe the person is a "double" or an imposition.
*   **Common Associations:** Most frequently seen in **paranoid schizophrenia**, but can also present in delusional disorders and organic delusional disorders.
*   **Mnemonic:** **CAP**gras = **C**aptured **A**nd **P**laced. The real person was captured and replaced with a copycat impostor.

## 2. Fregoli Syndrome
**Concept:** A delusional misidentification syndrome representing the exact conceptual opposite of Capgras. The patient falsely identifies complete strangers as a specific familiar person in disguise.
*   **Also Known As:** *Illusion de Fregoli*.
*   **Clinical Presentation:** The patient believes that a familiar person is constantly changing disguises and following them around. The disguised stranger is very often believed to be a persecutor out to harm the patient.
*   **Common Associations:** Paranoid schizophrenia and organic brain lesions.
*   **Mnemonic:** **F**regoli = **F**amiliar **F**aces everywhere. Strangers are perceived as familiar people in disguise.

## 3. Cotard Syndrome (Nihilistic Delusion)
**Concept:** A severe delusion of negation or nihilistic delusion where the patient believes that they do not exist, that their body parts are missing, dead, or rotting, or that the entire world is coming to an end.
*   **Clinical Presentation:** The patient may confidently claim impossible somatic scenarios, such as "my brain is completely dead," "my intestines have rotted away," or "I have no blood". In extreme forms, they may deny their own existence entirely. 
*   **Common Associations:** Classically and heavily associated with **severe depression** with psychotic features.
*   **Mnemonic:** **COT**ard = **C**orpse **O**n **T**he ward. The patient literally believes they are dead or rotting away.

## 4. Othello Syndrome (Delusional Jealousy)
**Concept:** A false, fixed belief that one's spouse or sexual partner is being unfaithful, completely without any justifiable evidence.
*   **Also Known As:** Conjugal paranoia, delusional jealousy, or delusion of infidelity.
*   **Clinical Presentation:** The individual obsessively gathers trivial and circumstantial "evidence" (e.g., disarrayed clothing, a subtly misplaced item) to support their unshakable belief of infidelity. This pathology can lead to extreme anger, relentless confrontation, and dangerous or violent behavior directed toward the partner.
*   **Common Associations:** Highly associated with **chronic alcoholism** (alcohol dependence) and paranoid personality traits.
*   **Mnemonic:** Named directly after Shakespeare's play *Othello*, whose tragic protagonist murdered his wife Desdemona due to extreme, manipulated, and unfounded jealousy.

## 5. De Clerambault's Syndrome (Erotomania)
**Concept:** A delusional conviction that another person is deeply and secretly in love with the patient.
*   **Also Known As:** Erotomanic delusion or delusion of love.
*   **Clinical Presentation:** The object of the delusion is usually someone of a significantly higher social, political, or financial status (e.g., a famous actor, a politician, a superior at work, or the patient's doctor). The patient believes this person is communicating their love through secret signs, gestures, or coded messages. The patient often makes repeated, sometimes harassing, efforts to contact the object of their delusion.
*   **Common Associations:** Occurs most often in **women**. It can be a solitary delusional disorder or manifest as part of the broader schizophrenia spectrum.
*   **Mnemonic:** **DE CLER**ambault = **DE**eply **C**onvinced of **L**ove from an **E**lite **R**oyal (high status).

## Summary Table: Named Delusional Syndromes

| Syndrome / Delusion | Core False Belief | Classic Psychiatric Association |
| --- | --- | --- |
| **Capgras Syndrome** | <ul><li>Familiar person replaced by an exact impostor or double</li></ul> | <ul><li>Paranoid Schizophrenia</li></ul> |
| **Fregoli Syndrome** | <ul><li>Strangers are actually a familiar person in disguise (often a persecutor)</li></ul> | <ul><li>Schizophrenia</li><li>Organic brain disorders</li></ul> |
| **Cotard Syndrome** | <ul><li>Nihilistic belief that one is dead, rotting, missing organs, or the world has ended</li></ul> | <ul><li>Severe Depression with psychotic features</li></ul> |
| **Othello Syndrome** | <ul><li>Unjustified, fixed belief of spousal/partner infidelity</li></ul> | <ul><li>Chronic Alcoholism</li></ul> |
| **De Clerambault's Syndrome** | <ul><li>Belief that a person of much higher status is secretly in love with them</li></ul> | <ul><li>Erotomanic Delusional Disorder</li><li>More common in females</li></ul> |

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
