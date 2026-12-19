---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 410
---

# Subunit Vaccines

Subunit vaccines are specialized immunizations that incorporate only a particular [[antigen]] or immunogen of a pathogen, rather than the entire whole-cell microorganism. Because only a specific subviral component or bacterial component is necessary to initiate an immune response, these extracted molecules are sufficient to train the host's immune system.

> [!warning] Diagram Alert
> flowchart showing the extraction of a viral gene, insertion into a yeast plasmid, and subsequent production of purified subunit antigens

### Mechanism of Production
Most modern subunit vaccines are manufactured utilizing [[DNA recombinant technology]]. 
1. **Gene Isolation:** The specific [[Gene|gene]] coding for the desired pathogen antigen is isolated.
2. **Integration:** This genetic material is integrated into the chromosome of a host vector, typically bacteria or baker's yeast.
3. **Replication & Harvesting:** As the host organisms multiply, they express and yield large quantities of the target antigen. 
4. **Purification:** The produced antigen is extracted, purified, and formulated into the final vaccine.

### Advantages and Disadvantages

**Advantages**
* **Exceptional Safety:** Because they contain no live genetic material of the pathogen, there is zero risk of the vaccine reverting to a virulent form or causing the target disease.
* **Fewer Adverse Reactions:** Unlike killed vaccines or whole-cell vaccines, subunit vaccines are highly purified and lack the extraneous microbial components that typically cause local side effects or reactogenicity. 

**Disadvantages**
* **Lower Immunogenicity:** Because the isolated antigens lack the full context of a live pathogen, they may elicit a weaker or shorter-lived immune response.
* **Need for Adjuvants and Boosters:** To achieve robust protection, they frequently require the addition of [[adjuvants]] (substances that enhance the immune response) and multiple booster doses.

### Important Examples of Subunit Vaccines

| **Vaccine** | **Target Antigen / Component** | **Pathogen/Disease** |
| :--- | :--- | :--- |
| **[[Hepatitis B vaccine]]** | [[Viral Hepatitis B and C\|Hepatitis B surface antigen]] ([[Hepatitis B\|HBsAg]]) | Hepatitis B virus |
| **[[HPV vaccine]]** | L1 major capsid protein | [[Human Papilloma Virus\|Human papillomavirus]] |
| **[[Pneumococcal vaccine]]** | Capsular polysaccharides (up to 23 distinct types) | Streptococcus pneumoniae |
| **[[Bordetella Pertussis\|Acellular pertussis vaccine]]** | Purified Bordetella pertussis antigens | Whooping cough |
| **Anthrax vaccine** | Non-infectious culture filtrate | [[Bacillus anthracis]] |

*Note: In the case of the hepatitis B vaccine, the gene coding for the HBsAg is specifically inserted into the chromosome of baker's yeast to synthesize the required subviral component.*

> **Mnemonic:** **HaPPy Subunits**
> Use this to remember the classic examples of subunit/extract vaccines:
> * **H**epatitis B
> * **P**apillomavirus (HPV)
> * **P**neumococcus (and **P**ertussis acellular)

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
