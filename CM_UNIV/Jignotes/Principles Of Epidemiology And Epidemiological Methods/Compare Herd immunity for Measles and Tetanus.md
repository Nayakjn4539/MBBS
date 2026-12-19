---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 53
---

# Compare Herd immunity for Measles and Tetanus

### **<u>Concept of Herd Immunity</u>**
**Herd immunity** (or community immunity) is the resistance of a group or community to the invasion and spread of an infectious agent, based on a high proportion of individual members being immune. It acts as an immunological barrier that breaks the chain of infection, protecting susceptible individuals who cannot be vaccinated. 

However, the applicability of herd immunity completely changes depending on the mode of transmission of the disease. 

---

### **<u>Herd Immunity in Measles</u>**
Measles is a highly contagious disease transmitted from person to person via droplet infection and droplet nuclei. 
*   **Role of Herd Immunity:** Extremely critical. Because the virus is passed directly between humans, a high number of immune individuals in a population prevents the virus from finding susceptible hosts, effectively halting the epidemic. 
*   **Herd Immunity Threshold (HIT):** The proportion of immune individuals required to stop transmission. For measles, the HIT is very high, ranging from **83% to 94%**.
*   **Epidemiological Impact:** Mass vaccination campaigns (population strategy) can successfully eliminate measles from a geographical area by building strong herd immunity.

### **<u>Herd Immunity in Tetanus</u>**
Tetanus is an acute disease caused by the exotoxin of *Clostridium tetani*, whose spores are found in soil, dust, and animal feces. 
*   **Role of Herd Immunity:** **None.** Tetanus is a unique disease where herd immunity *does not protect the individual*.
*   **Why it fails:** Tetanus has **zero** person-to-person communicability. The infection is acquired strictly through environmental contamination of wounds (e.g., stepping on a rusty nail or unhygienic delivery practices). 
*   **Epidemiological Impact:** Even if 99% of a community is vaccinated against tetanus, the 1% who are unvaccinated remain fully susceptible to the disease if exposed to the soil. Every individual must be actively immunized with the tetanus toxoid to be protected.

---

### **<u>Comparative Summary Table</u>**

| Feature | Measles | Tetanus |
| :--- | :--- | :--- |
| **Causative Agent** | RNA paramyxovirus | *Clostridium tetani* |
| **Reservoir** | Humans (Cases) | Environment (Soil, dust, animal feces) |
| **Mode of Transmission** | Person-to-person (Airborne/Droplets) | Environmental (Contaminated wounds) |
| **Period of Communicability** | 4 days before to 5 days after rash | None |
| **Role of Herd Immunity** | **Highly Effective** | **Zero (Does not exist)** |
| **Herd Immunity Threshold** | 83% - 94% | Not Applicable |
| **Public Health Strategy** | Mass vaccination to protect the "herd" | Universal individual vaccination |

---

### **<u>Clinical Relevance</u>**
*   **Outbreak Management:** For measles, if an outbreak occurs, you must immediately vaccinate the community to boost herd immunity and break the chain of transmission. For tetanus, post-exposure prophylaxis (cleaning the wound, giving tetanus toxoid and/or immunoglobulins) is managed entirely on a personalized, case-by-case basis.
*   **Neonatal Protection:** Eradication of Neonatal Tetanus relies completely on safe, hygienic delivery practices (the "5 Cleans") and immunizing the pregnant mother to pass individual passive immunity to the baby. Herd immunity cannot save an infant from a contaminated umbilical blade.

---

### **<u>Mnemonic to Remember</u>**
To easily remember the difference in herd immunity for these two diseases, remember:

**"Measles needs the Masses, Tetanus is in the Turf."**
*   **<u>M</u>**easles needs the **<u>M</u>**asses $\rightarrow$ Requires community/herd immunity.
*   **<u>T</u>**etanus is in the **<u>T</u>**urf (soil/dirt) $\rightarrow$ No person-to-person spread, so herd immunity does not work. You must protect your own toes!

---
> [!warning] Diagram Alert
> A side-by-side flowchart comparing disease transmission. The left side shows "Person-to-Person Spread" (Measles) with a sick individual trying to infect a susceptible person but being blocked by a "shield" of vaccinated people (Herd Immunity). The right side shows "Environmental Exposure" (Tetanus) with a single unvaccinated person stepping on a rusty nail in the dirt, completely unaffected by the vaccinated people standing nearby, illustrating the failure of herd immunity.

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
