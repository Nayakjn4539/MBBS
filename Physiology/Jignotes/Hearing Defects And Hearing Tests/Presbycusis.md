---
status: pending
tags: []
subject: Physiology
topic: Hearing Defects And Hearing Tests
up: 1479
---
# Presbycusis

**Definition**
Presbycusis is a progressive, age-related form of [[sensorineural deafness]] characterized by a gradual and bilateral decline in hearing acuity. It is the most common sensory defect associated with aging.

**Epidemiology**
* Highly prevalent in the elderly population.
* Affects more than **one-third (>33%) of individuals over the age of 75**.

**Pathophysiology and Etiology**
* **Cellular Degeneration:** The primary mechanism is the senile degeneration and gradual, cumulative loss of hair cells and auditory neurons within the inner ear.
* **Anatomical Target:** The damage predominantly localizes to the base of the [[cochlea]], which is the anatomical region responsible for transducing high-frequency sound waves. 
* **Multifactorial Nature:** While age is the primary driver, the disorder is multifactorial, resulting from a combination of genetic factors and a lifetime of exposure to [[Echinococcus granulosis#Environmental Factors|environmental factors]] (such as ambient noise and ototoxic chemicals).

**Clinical Features**
* Gradual, symmetric loss of hearing.
* Early and profound inability to hear **high-frequency sounds** (high-pitch).
* Progressive difficulty in speech discrimination, particularly in environments with significant background noise.

**Diagnostic Evaluation: Audiometry**
> [!warning] Diagram Alert
> Audiogram showing high-frequency sensorineural hearing loss characteristic of presbycusis
* An [[Audiometry|audiogram]] provides an objective measurement of the hearing deficit across the auditory spectrum.
* **Key Findings:**
  * Exhibits a classic pattern of nerve deafness.
  * Demonstrates a prominent downward slope at the higher frequencies, indicating significant high-frequency hearing loss.
  * Hearing loss is evident in both air conduction and bone conduction tests. A simultaneous drop in both confirms that the defect lies in the neural/sensory apparatus rather than the mechanical sound-conducting structures of the middle ear.

**Summary of Presbycusis Characteristics**

| Feature | Clinical Characteristic |
| :--- | :--- |
| **Type of Hearing Loss** | Sensorineural deafness |
| **Primary Mechanism** | Cumulative loss of hair cells and neurons |
| **Anatomical Site** | Base of the cochlea |
| **Frequencies Affected** | High-frequency sounds (initially and most severely) |
| **Audiometry Profile** | Equal deficits in both air conduction and bone conduction |
| **Contributing Factors** | Aging, genetic factors, and environmental factors |

**Mnemonic**
To remember the key features of Presbycusis, think of **HEAR**:
* **H**igh-frequency loss (due to damage at the base of the cochlea)
* **E**lderly population (affects >33% of people over 75)
* **A**udiogram confirms sensorineural deafness (both air and bone conduction are equally decreased)
* **R**eceptor loss (senile degeneration of hair cells and auditory neurons)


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
