---
status: pending
tags: []
subject: Pharmacology
topic: Bronchial Asthma
up: 215
---

# Monoclonal Antibodies for Bronchial Asthma

### Anti-IgE Therapy

**Omalizumab**
Omalizumab is a recombinant humanized monoclonal antibody specifically designed to target and bind to human [[IgE#Immunoglobulin E|Immunoglobulin E]] ([[IgE]]). It is an essential biological therapy utilized when conventional therapies fail to manage bronchial asthma.

*   **Mechanism of Action (MOA):**
    *   Binds directly to circulating IgE in the blood, preventing it from attaching to high-affinity IgE receptors (FcεRI) located on the surface of mast cells and [[basophils]].
    *   Reduces the amount of surface-bound IgE, which severely limits the degranulation process and the subsequent release of inflammatory mediators (e.g., [[histamine]], [[leukotrienes]]) responsible for the allergic response.
    *   Also shown to decrease the expression of FcεRI on [[dendritic cells]] and enhance the secretion of type 1 interferons upon exposure to viruses like rhinovirus, offering enhanced protection against virally induced asthma exacerbations.
*   **Indications:** 
    *   Targeted for patients with severe persistent allergic asthma that remains poorly controlled despite the use of high-dose inhaled corticosteroids and conventional therapy.
    *   Can significantly reduce the requirement for oral corticosteroids and minimize asthma exacerbations.
*   **Administration and Dosage:**
    *   Administered via subcutaneous injection every 2 to 4 weeks.
    *   The specific dose is determined by the patient's baseline titer of circulating total IgE and their body weight.
*   **Adverse Effects:**
    *   **[[Anaphylaxis]]:** A rare (<0.1%) but highly serious complication; patients must be monitored post-injection.
    *   Other reported effects include arthralgia, [[fever]], skin rash, and an increased susceptibility to infections.
    *   Rarely, new [[Xeroderma Pigmentosum#Malignancies|malignancies]] have been reported with its use.

> [!warning] Diagram Alert
> Flowchart illustrating the binding of Omalizumab to free IgE in the bloodstream, thereby preventing IgE from docking onto the FcεRI receptors of a mast cell and halting subsequent degranulation and mediator release.

---

### Anti-IL-5 Therapy

Interleukin-5 (IL-5) is the primary cytokine responsible for the recruitment, activation, and survival of [[Neutrophil Structure and Function|eosinophils]] in the airway, making it a prime target for patients suffering from eosinophilic asthma.

**1. Mepolizumab & Reslizumab**
*   **Mechanism of Action:** These are [[monoclonal antibodies]] that bind directly to circulating IL-5, neutralizing it and preventing it from binding to its receptor on the surface of eosinophils.
*   **Indications:** Maintenance treatment for severe eosinophilic asthma that is inadequately controlled by conventional therapy.
*   **Administration:** 
    *   Mepolizumab: Administered via subcutaneous injection.
    *   Reslizumab: Administered exclusively via intravenous infusion.

**2. Benralizumab**
*   **Mechanism of Action:** Unlike the other two agents, benralizumab is a cytolytic monoclonal antibody that binds directly to the alpha chain of the IL-5 receptor (Anti-IL-5 Rα) on the surface of eosinophils. This binding induces rapid and efficient depletion of circulating eosinophils via [[apoptosis]] or antibody-dependent cellular cytotoxicity.
*   **Indications:** Used as an add-on maintenance treatment in patients with severe eosinophilic asthma.
*   **Administration:** Administered via subcutaneous injection.

**Adverse Effects & Limitations (Class Wide):**
*   Their widespread use is primarily restricted by high cost.
*   Reactions can include injection site reactions, fever, arthralgia, and potential increased risk for infections.

---

### Comparison of Biological Therapies in Asthma

| Feature | Anti-IgE Therapy | Anti-IL-5 Therapy |
| :--- | :--- | :--- |
| **Target** | Immunoglobulin E (IgE) | Interleukin-5 (IL-5) or IL-5 receptor |
| **Representative Drugs** | Omalizumab | Mepolizumab, Reslizumab, Benralizumab |
| **Primary Indication** | Severe allergic asthma | Severe eosinophilic asthma |
| **Cellular Impact** | Prevents activation of mast cells & basophils | Prevents recruitment, activation, & survival of eosinophils |
| **Route of Administration**| Subcutaneous | Subcutaneous (Mepolizumab, Benralizumab), Intravenous (Reslizumab) |
| **Key Adverse Risk** | Anaphylactic reactions (rare) | Injection site reactions, Infections |

---

### Mnemonics for Asthma Biologics

**"Oh My Allergies!"** 
*   **O** - Omalizumab 
*   **M** - **M**ast cell degranulation blocked
*   **Y** - **Y**-shaped antibodies targeted (Anti-IgE)
*   **Allergies** - Specifically for Allergic Asthma

**"MR. B loves Eosinophils"** (The Anti-IL-5 drugs)
*   **M** - Mepolizumab (Binds IL-5)
*   **R** - Reslizumab (Binds IL-5, IV route)
*   **B** - Benralizumab (Binds IL-5 Receptor)
*   *These drugs stop eosinophils in severe eosinophilic asthma!*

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
