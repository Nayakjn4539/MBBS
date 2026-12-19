---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 200
---

# Roseola Infantum

### **Introduction & Etiology**
*   Roseola infantum, also known as exanthema subitum, is a generally harmless, self-limiting viral infection that is very common in infants and toddlers.
*   **Causative Organisms**:
    *   Most commonly caused by Human herpes virus 6B (HHV6B).
    *   Less commonly caused by Human herpes virus 7 (HHV7).

### **Clinical Features**
*   **Age group**: Typically affects children between 6 months to 3 years of age, often presenting around 1 year of age.
*   **General Appearance**: Children characteristically maintain a non-toxic appearance and remain relatively active despite having a remarkably high fever.
*   **Prodromal Phase**:
    *   Sudden onset of very high fever (often >40°C) lasting for typically 3 to 4 days.
    *   Often accompanied by mild catarrh, malaise, and sometimes febrile seizures.
    *   Clinical examination during this febrile phase usually reveals no specific localizing findings.
*   **Rash Phase**:
    *   **Hallmark Feature**: The characteristic rose-pink maculopapular rash appears *concurrently with the abrupt remission of the fever* (the rash emerges exactly as the temperature drops to normal).
    *   **Distribution**: The rash usually erupts on the trunk first and then spreads centrifugally to the face and extremities.
    *   **Appearance**: Diffuse, rose-pink, macular or maculopapular lesions.
    *   **Desquamation**: The rash resolves without any skin peeling or desquamation.

> [!warning] Diagram Alert
> Flowchart illustrating the clinical timeline of Roseola Infantum: 3-4 days of high fever without a focus, followed by an abrupt drop in temperature and the simultaneous appearance of a maculopapular rash starting on the trunk

*Mnemonic:*
**ROSE**ola:
**R**ash appears as fever drops
**O**n the trunk first
**S**ixth disease (caused by HHV6B)
**E**xtremely high fever / Epilepsy (febrile seizures)

### **Diagnosis & Investigations**
*   The diagnosis is primarily clinical, heavily relying on the classic temporal sequence of a multi-day high fever followed by the sudden appearance of a rash upon defervescence.
*   **Blood count**: [[Neutropenia]] is characteristically found during the laboratory evaluation of these patients.
*   Because of the high fever and lack of initial localizing signs during the prodrome, patients are often suspected of having sepsis, leading to septic screens (blood cultures) and the initiation of intravenous antibiotics. The true diagnosis becomes clear once the fever breaks and the rash appears.

### **Differential Diagnosis**
Roseola infantum must be differentiated from other childhood infections that cause a generalized maculopapular rash:

*   **[[Measles]]**: The rash starts behind the ears and face and spreads downwards; the fever *peaks and persists* as the rash appears; the child looks extremely toxic and unwell; accompanied by severe conjunctivitis, coryza, and pathognomonic Koplik spots.
*   **[[Rubella]]**: Features a mild fever, a fine pinkish rash that starts on the face and spreads rapidly, and characteristic tender occipital/postauricular lymphadenopathy.
*   **Slapped-cheek disease ([[Erythema infectiosum]])**: Caused by parvovirus B19, characterized by a prominent red rash on the cheeks.
*   **Drug reactions**: Allergic reactions, such as those following the use of aminopenicillins, can present with a very similar widespread maculopapular rash.

| Feature | Roseola Infantum | Measles | Rubella |
| :--- | :--- | :--- | :--- |
| **Causative Agent** | HHV6B, HHV7 | Measles virus | Rubella virus |
| **Prodrome** | High fever (3-4 days), mild catarrh, child appears non-toxic | High fever, severe coryza, conjunctivitis, toxic appearance | Mild fever, mild catarrh |
| **Onset of Rash vs Fever** | Rash appears *as fever subsides* | Fever peaks/persists as rash appears | Coincides with mild fever |
| **Rash Distribution** | Starts on trunk $\rightarrow$ face/limbs | Starts behind ears/face $\rightarrow$ trunk/limbs | Starts on face $\rightarrow$ rapidly to body |
| **Key Distinguishing Sign** | Sudden defervescence with rash onset | Koplik spots, severe systemic illness | Tender occipital lymphadenopathy |

### **Management & Complications**
*   **Management**:
    *   The illness is completely benign and self-limiting.
    *   Treatment is purely symptomatic and supportive (e.g., adequate hydration and antipyretics like paracetamol for comfort).
    *   If intravenous antibiotics were empirically started for the high fever, they can be safely discontinued once the characteristic rash appears and the viral etiology is confirmed.
*   **Complications**:
    *   **Febrile seizures** are the most common complication, triggered by the sudden and excessively high spike in body temperature during the early prodromal phase of the infection.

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
