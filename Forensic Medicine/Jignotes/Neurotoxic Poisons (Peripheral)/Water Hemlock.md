---
status: pending
tags: []
subject:
topic:
up: 228.2
Date: 2026-04-30
Time: 06:52
video link:
---
# **Water Hemlock (Cicuta maculata)**

**Water Hemlock** is a highly toxic weed belonging to the family Umbelliferae. It commonly grows along the banks of lakes, streams, and marshy environments.

#### **Morphological Characteristics**

- **Roots:** The plant is uniquely characterized by its thick, hollow, tuberous roots.
- **Misidentification:** It is notoriously mistaken for wild edible plants, most commonly Daucus carota (Queen Anne’s lace or wild carrot), making it a frequent culprit in accidental poisonings.

#### **Toxicological Profile**

- **Toxic Parts:** While _all parts_ of the plant are poisonous, the **root** contains the highest concentration of the toxin.
- **Active Principle:** The primary toxic principle is **cicutoxin**, which ranks among the most potent biotoxins known.
- **Mechanism of Action:** Cicutoxin acts by causing an intense **over-stimulation of central cholinergic pathways**, leading to profound neurotoxicity and massive central nervous system discharges.

#### **Clinical Features**

The clinical presentation of Water Hemlock toxicity is rapid and devastating, predominantly affecting the gastrointestinal and central nervous systems:

1. **Gastrointestinal:** Nausea, profound vomiting, and severe abdominal pain.
2. **Central Nervous System (CNS):** The hallmark of this poisoning is the sudden onset of **powerful, intractable convulsions**. These seizures frequently progress to lethal status epilepticus.

#### **Management and Treatment**

Immediate and aggressive medical intervention is critical due to the rapid onset of fatal convulsions:

- **Gastric Decontamination:** Prompt stomach wash (gastric lavage) and the administration of activated charcoal should be performed if the airway is secure.
- **Seizure Control:** Intravenous _diazepam_ or _barbiturates_ are the first line of defense against convulsions. In refractory cases, the administration of general anaesthesia and/or neuromuscular blockade becomes mandatory to prevent muscular damage, hyperthermia, and anoxia.
- **Elimination:** Haemodialysis may be beneficial in enhancing the elimination of the toxin from the bloodstream.
- **Supportive Care:** Aggressive supportive measures, including securing the airway and mechanical ventilation, must be instituted immediately.

#### **Medicolegal Aspects**

- **Accidental Poisoning:** Almost all cases of Water Hemlock poisoning are **accidental**. They frequently occur when foragers or children mistakenly harvest and consume the tuberous roots, confusing them with edible wild plants.
- **Homicide/Suicide:** Extremely rare due to the plant's localized growth and the dramatic, agonizing nature of the toxicity.

#### **Autopsy Findings**

While highly specific postmortem findings are absent for cicutoxin, the autopsy generally reveals:

- Fragments of the characteristic tuberous roots may be recovered from the stomach contents and should be preserved for botanical identification.
- Signs of intense asphyxia, cyanosis, and cerebral edema secondary to prolonged status epilepticus and terminal respiratory failure.

---

**Mnemonic to remember Water Hemlock toxicity:** Think of the word **"CICUTA"**

- **C** - **Cholinergic** over-stimulation (Mechanism)
- **I** - **Intestinal** distress (nausea, vomiting, pain)
- **C** - **Convulsions** (progressing to lethal status epilepticus)
- **U** - **Umbelliferae** family
- **T** - **Tuberous** roots (most toxic part of the weed)
- **A** - **Accidental** ingestion (frequently mistaken for Queen Anne's lace/_Daucus carota_)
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
