---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 77
---

# Difference between elimination and eradication

# Disease Elimination vs. Disease Eradication

Understanding the difference between elimination and eradication is crucial in epidemiology, as these terms represent distinct milestones in the spectrum of disease control.

> [!warning] Diagram Alert
> Flowchart showing the sequence of disease control progressing from: Disease Control → Disease Elimination → Disease Eradication

### **1. Disease Elimination**
Elimination is an intermediate goal between disease control and eradication. It refers to the **complete interruption of transmission** of a disease within a **defined geographical area** or region. 

*   **Geographical Scope:** It is strictly a *regional* or *local* phenomenon.
*   **Agent Status:** The causative organism may still persist in the environment or animal reservoirs.
*   **Intervention Required:** Because the infectious agent still exists globally, public health interventions (like vaccination and active surveillance) *must continue* to prevent the re-establishment of transmission. 
*   **Target:** The goal is usually to achieve a zero-case rate and maintain it for at least 3 years.
*   **Examples of Diseases Eliminated from India:** 
    *   Guinea worm (Dracunculiasis)
    *   Yaws
    *   Maternal and Neonatal Tetanus
    *   Poliomyelitis
    *   Leprosy (Eliminated as a public health problem, defined as prevalence <1/10,000)

### **2. Disease Eradication**
Eradication literally means to *"tear out by the roots"*. It implies the absolute termination of all transmission of an infection by the **complete extermination of the infectious agent** in nature. 

*   **Geographical Scope:** It is an *absolute* and *global* phenomenon. A disease cannot be "eradicated" from just one country; it must be wiped out worldwide.
*   **Agent Status:** The pathogen ceases to exist in nature. 
*   **Intervention Required:** Once global eradication is certified, routine intervention measures (like mass vaccination programs) are no longer needed and can be halted.
*   **All-or-None Phenomenon:** Eradication is an absolute process, not a relative goal.
*   **Examples:**
    *   **Smallpox** is the *only* human disease to have been successfully eradicated globally (declared on May 8, 1980).
    *   **Upcoming Targets for Global Eradication:** Polio, Measles, and Guinea worm.

---

### **Key Differences at a Glance**

| Feature | Disease Elimination | Disease Eradication |
| :--- | :--- | :--- |
| **Definition** | Interruption of disease transmission. | Complete extermination of the infectious agent. |
| **Geographic Scope** | **Regional / Local** phenomenon (e.g., a country or continent). | **Global** phenomenon (the entire planet). |
| **Status of Agent** | Pathogen may still survive in the environment or other regions. | Pathogen is permanently wiped out from nature. |
| **Continued Interventions**| **Required** (vaccinations/surveillance must continue to prevent re-entry). | **Not Required** (vaccinations can be stopped). |
| **Nature of Goal** | Relative and intermediate goal. | Absolute, *"All-or-none"* phenomenon. |
| **Examples** | Polio, Yaws, Guinea Worm, Neonatal Tetanus in India. | Smallpox (Globally). |

---

### **Mnemonics to Remember**

**1. The Concept:**
*   **ELIMINATION** = **E**xile *(The disease is kicked out of your country, but it still lives somewhere else).*
*   **ERADICATION** = **E**xtinct *(The disease agent is gone from the Earth forever, like the dinosaurs).*

**2. Diseases Eliminated in India:**
👉 *"**P**lease **G**ive **M**e **Y**our **L**aptop"*
*   **P**olio
*   **G**uinea worm
*   **M**aternal & Neonatal Tetanus
*   **Y**aws
*   **L**eprosy *(Eliminated as a public health problem)*

**3. Future Global Eradication Targets:**
👉 *"**P**lease **M**ake **G**one"*
*   **P**olio
*   **M**easles
*   **G**uinea worm

---

### **Clinical & Public Health Relevance**
*   **Vaccination Policies:** The distinction dictates national health budgets and protocols. For example, because smallpox is **eradicated**, we no longer administer the smallpox vaccine, saving billions of dollars and preventing vaccine side effects globally. Conversely, even though Polio is **eliminated** in India, we must continue administering the Polio vaccine (Pulse Polio Immunization) because the virus still exists in countries like Pakistan and Afghanistan, posing a constant threat of importation. 
*   **Surveillance:** Elimination requires aggressive, highly sensitive surveillance (like Acute Flaccid Paralysis surveillance for Polio) to catch any imported cases immediately before they cause an outbreak.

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
