---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 87
---

# Enlist the factors which contribute to herd immunity

### **Factors Contributing to Herd Immunity**

Herd immunity (also known as community immunity) is the resistance of a group to the invasion and spread of an infectious agent, based on a high proportion of immune individuals in that population. It provides an immunological barrier that makes it difficult to maintain a chain of infection. 

The primary elements and factors that contribute to herd immunity are:

**1. Clinical and Subclinical Infections**
The natural occurrence of manifest (clinical) and hidden (subclinical) infections within the community exposes the population to the disease agent, naturally building up the community's collective immunity.

**2. Immunization of the Herd**
An ongoing, widespread active immunization program is the most critical factor. By artificially reducing the number of susceptible individuals in the community, mass vaccination keeps the herd immunity at a sufficiently high level to prevent epidemic outbreaks.

**3. Herd Structure**
Herd immunity heavily depends on the composition of the population, known as the herd structure. Herd structure is *never constant* and is subject to continuous variation due to the following determinants:

| Determinants of Herd Structure | Description |
| :--- | :--- |
| **Population Dynamics** | The continuous addition of susceptible individuals through **new births** and **in-migration**, or the loss of immune individuals through **deaths** and **out-migration**, constantly alters the immune-to-susceptible ratio. |
| **Ecological Factors** | The presence and distribution of alternative animal hosts and potential insect vectors that can harbor and transmit the infectious agent. |
| **Socio-Environmental Factors** | Social habits, living conditions, overcrowding, and environmental sanitation that can either favor or inhibit the spread of infection from host to host. |

---

### **Mnemonic to Remember**
Just remember that **ICE** freezes the spread of an epidemic! 🧊
*   **I** – **I**mmunization of the herd 
*   **C** – **C**linical and subclinical infections 
*   **E** – **E**nvironmental and herd structure (births, deaths, migration, hosts)

---

### **Clinical Relevance**
*   **Diseases Controlled:** Herd immunity is highly relevant and effective for diseases transmitted directly from person-to-person. If herd immunity reaches a specific threshold (e.g., ~80-86% for Polio, 83-94% for Measles), disease transmission is completely disrupted, eventually leading to elimination.
*   **The Exceptions:** Herd immunity *<u>does not</u>* protect the individual in cases of **Tetanus** or **Rabies**. In these diseases, the pathogen is acquired directly from the environment (soil) or an animal bite, not from other humans, making community protection irrelevant.

> [!warning] Diagram Alert
> A flowchart demonstrating the three pillars of Herd Immunity (Immunization, Natural Infections, and Herd Structure Dynamics) converging to create an Immunological Barrier that blocks the transmission of an infectious agent to a susceptible host.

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
