---
status: pending
tags: []
subject: Dermatology
topic: Urticaria And Erythemas
up: 185
---

# Anaphylaxis

Anaphylaxis is an acute, severe, and frequently life-threatening immunologic reaction that often involves multiple organ systems. It requires rapid clinical recognition and immediate medical intervention.

#### Pathogenesis
The underlying mechanism is a **[[Type I hypersensitivity reaction]]**. 
* It is mediated by **[[IgE#Immunoglobulin E|immunoglobulin E]]** ([[IgE]]).
* The chief effector cell is the **mast cell**, which undergoes degranulation upon exposure to an offending antigen, releasing potent chemical mediators such as **[[histamine]]**.

#### Etiology and Triggers
Causative agents can be successfully identified in up to two-thirds of cases, and recurrent attacks are the general rule if the trigger is not avoided.
* **Medications:** Antibiotics (especially [[penicillins]]) and other drugs are the most common culprits for serious anaphylactic reactions.
* **Radiology:** Radiographic contrast agents frequently trigger reactions.
* **Envenomation:** Hymenoptera stings (e.g., bees, wasps) are the second most frequent cause.
* **Dietary:** Ingestion of food allergens, notably crustaceans, plays a major role.
* **Physical Triggers:** Exercise-induced anaphylaxis occurs and often depends on "priming" by prior ingestion of specific food, while [[aspirin]] can act as an additional exacerbating factor.

*Mnemonic to remember common triggers of Anaphylaxis:* **PRICE**
* **P**enicillins
* **R**adiographic contrast agents
* **I**nsect stings (Hymenoptera)
* **C**rustaceans (and other foods)
* **E**xercise 

#### Clinical Features
Anaphylaxis features acute, multisystem involvement. The onset is frequently heralded by cutaneous signs, rapidly followed by respiratory, cardiovascular, and gastrointestinal compromise.

| Organ System | Clinical Signs and Symptoms |
| :--- | :--- |
| **Cutaneous/Mucosal** | Scalp pruritus, diffuse erythema, [[urticaria]] (hives), and [[angioedema]]. |
| **Respiratory System (RS)** | Bronchospasm and laryngeal edema. |
| **Cardiovascular System (CVS)** | Hypotension and cardiac arrhythmia. |
| **Gastrointestinal Tract (GIT)** | Hyperperistalsis and [[Chronic abdominal pain\|abdominal pain]]. |

> *Note:* Patients with [[atopic dermatitis]] frequently have an associated risk of anaphylaxis, regardless of the underlying origin.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise recognition of multisystem anaphylactic symptoms progressing from cutaneous to cardiovascular shock

#### Management and Treatment
The cornerstone of managing anaphylaxis relies on avoiding the offending substance, providing immediate respiratory assistance, and administering [[Dermatomyositis#Pharmacotherapy|pharmacotherapy]].

**1. Respiratory Assistance**
Ensuring a stable airway and adequate oxygenation is the first priority.
* Maintain a **patent airway**.
* Provide **oxygen supplementation**.
* Initiate **assisted respiration** if spontaneous breathing is inadequate.
* Perform a **[[tracheostomy]]**, if needed, for severe laryngeal edema.

**2. Medical Treatment**
* **[[Epinephrine]] (Adrenaline injection):** The absolute primary treatment. Administer a 1:1000 aqueous solution at a dose of **0.3 to 0.5 mL** via subcutaneous injection or intramuscular injection. **Never administer intravenously** unless managing a [[cardiac arrest]]. This may need to be repeated after 10 minutes for severe systemic reactions.
* **Antihistamines:** Administer agents such as **Chlorpheniramine** (20 mg) via a slow intravenous route.
* **Systemic glucocorticoids:** Inject **[[Hydrocortisone]]** (100 mg) intravenously. Corticosteroids and epinephrine may be required for several days after severe reactions to prevent late-phase complications. 

**3. Long-Term Prevention and Prophylaxis**
* **Avoidance:** Complete avoidance of the known allergen/offending substance is best.
* **Emergency Preparedness:** Susceptible individuals must carry a source of **injectable epinephrine** for emergency self-administration.
* **Venom immunotherapy:** For patients with Hymenoptera stings allergies, hyposensitization through [[immunotherapy]] can significantly reduce the risk of anaphylaxis. These patients should be evaluated by an allergist, and rapid protocols like rush desensitization regimens or ultrarush sublingual immunotherapy have shown promise.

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
