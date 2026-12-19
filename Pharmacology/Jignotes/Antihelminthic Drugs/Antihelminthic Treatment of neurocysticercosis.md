---
status: pending
tags: []
subject: Pharmacology
topic: Antihelminthic Drugs
up: 1228
---

# Antihelminthic Treatment of Neurocysticercosis

[[Neurocysticercosis]] is a severe infection of the [[central nervous system]] caused by the larval stage (cysticerci) of the pork tapeworm, [[Taenia solium]]. It is a leading cause of acquired [[seizures]] worldwide. Management of this condition involves a careful, step-wise pharmacological approach that combines antihelminthic drugs to eradicate the parasites, along with symptomatic control using antiseizure drugs and [[Topical and Systemic Corticosteroids|corticosteroids]] to manage host inflammatory responses.

> [!warning] Diagram Alert
> Algorithm showing the step-wise management of neurocysticercosis, starting with seizure control and corticosteroids, followed by the initiation of antihelminthic therapy

### 1. Primary Antihelminthic Agents
The goal of specific antihelminthic therapy is the planned killing of the parenchymal cysticerci. Two primary drugs are utilized:

#### A. [[Albendazole]] (Drug of Choice)
*   **Status:** First-line agent (Drug of Choice) for neurocysticercosis. 
*   **Mechanism of Action:** Binds to beta-tubulin in the parasite, inhibiting microtubule polymerization. This blocks glucose transport, immobilizing and slowly killing the parasite.
*   **Pharmacokinetics:** Oral absorption is inconsistent but is significantly enhanced when the drug is administered with a **fatty meal** (which is highly recommended for treating tissue infections like neurocysticercosis). It undergoes first-pass metabolism to albendazole sulfoxide, a potent active metabolite that easily crosses the Blood-Brain Barrier to exert its effects in the central nervous system.
*   **Adverse Effects:** Generally well tolerated for short courses (causing mild headache or nausea). Prolonged use can result in [[Alopecia Areata|alopecia]], fever, [[jaundice]], and [[neutropenia]].

#### B. [[Praziquantel]] (Alternative Agent)
*   **Status:** Second-line agent for neurocysticercosis.
*   **Mechanism of Action:** Increases the permeability of the parasite's cell membrane to [[calcium]], leading to rapid contracture and paralysis.
*   **Dosage & Administration:** Administered at a higher dose (50 mg/kg daily in 3 divided doses) for 15–30 days to kill larvae lodged in the brain.
*   **Contraindications:** Strictly contraindicated in ocular cysticercosis, as the destruction of the organism within the eye can cause irreversible visual damage.
*   **Adverse Effects:** Bitter taste, nausea, abdominal pain, headache, and dizziness. Neurological complications can arise rapidly as a systemic reaction to the destroyed parasites.

### 2. Comparison of Albendazole and Praziquantel

| Feature | Albendazole | Praziquantel |
| :--- | :--- | :--- |
| **Clinical Preference** | First choice (higher efficacy against larvae) | Second choice |
| **Cellular Target** | Parasite beta-tubulin | Cell membrane calcium channels |
| **CNS Penetration** | Excellent (as albendazole sulfoxide) | Good (crosses blood-brain barrier) |
| **Effect of Food** | Enhanced absorption with a fatty meal | Take with food to reduce GI upset |

### 3. Adjunctive Therapy in Neurocysticercosis
Antihelminthic therapy alone is insufficient and potentially dangerous because the death of the cysts triggers a massive local inflammatory response in the brain, which can exacerbate seizures and [[cerebral edema]]. 

*   **Corticosteroids:** Agents like [[dexamethasone]] or [[prednisolone]] **MUST** be administered concurrently with or slightly before the antihelminthic drugs. Providing this corticosteroid cover suppresses the acute inflammatory response to the dying cysticerci, thereby preventing severe neurological complications and future episodes of reactive seizures.
*   **Antiseizure Drugs:** Symptomatic treatment for seizures using medications like [[phenytoin]] or [[carbamazepine]] is critical. Removing the active cysts via antihelminthic therapy may eventually abolish the cause of the seizures, potentially allowing the patient to avoid lifelong antiseizure therapy. 

### 4. Crucial Drug Interactions
A major pharmacological challenge in treating neurocysticercosis occurs when combining the necessary antiseizure drugs, corticosteroids, and antihelminthic drugs:

*   **Failure of Praziquantel:** Co-administering dexamethasone, phenytoin, or carbamazepine induces hepatic enzymes, which heavily increases the metabolism of praziquantel. This drastically decreases the bioavailability of praziquantel, often leading to therapeutic failure. 
*   **Advantage of Albendazole:** Albendazole is generally preferred over praziquantel precisely because its active metabolite levels are less detrimentally impacted by these concurrent therapies, ensuring sustained drug efficacy. Conversely, [[cimetidine]] can increase praziquantel levels by inhibiting its metabolism.

### 5. Memory Aid
To easily remember the step-wise management components for neurocysticercosis, use the mnemonic **C-A-P-S**:
*   **C** - **Corticosteroids** (Must be given to reduce inflammation from dying cysts!)
*   **A** - **Albendazole** (1st choice, take with fat!)
*   **P** - **Praziquantel** (2nd choice, beware of drug interactions!)
*   **S** - **Seizures** (Control them first with phenytoin or carbamazepine)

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
