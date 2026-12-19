---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 811
---

# Salpingitis

**Important Note:** *While the provided sources discuss the etiology and certain complications of salpingitis, comprehensive details regarding its gross/microscopic morphology and clinical features have been supplemented with standard pathological knowledge from outside the given sources to ensure an exam-ready response. You may want to independently verify the supplemented information.*

#### Definition
Salpingitis is the acute or chronic inflammation of the [[Fallopian tubes]]. It is a major component of [[pelvic inflammatory disease]] (PID) and represents a significant cause of morbidity in the female genital tract.

#### Etiology and Causative Organisms
Acute and chronic infections of the Fallopian tubes are triggered by a wide variety of pathogens. 
*   **Acute Bacterial Salpingitis**: Characteristically caused by Gram-positive cocci and Gram-negative organisms. 
*   **Granulomatous Salpingitis**: Often caused by [[Mycobacterium tuberculosis]].

| Organism Category | Implicated Pathogens |
| :--- | :--- |
| **Gram-positive cocci & others** | staphylococci, streptococci, [[Streptococcus Pneumoniae\|pneumococci]], meningococci, and gonococci. |
| **Gram-negative bacilli** | [[Escherichia coli]], [[Pseudomonas aeruginosa]]. |
| **Anaerobes & Higher bacteria** | [[Actinomycosis]]. |
| **Mycobacteria** | Mycobacterium tuberculosis (leading to tuberculous salpingitis). |

> **Mnemonic for common pathogens causing Salpingitis:**
> **S**ome **S**erious **P**athogens **M**ake **G**irls **E**xperience **P**elvic **A**che.
> **S**taphylococci, **S**treptococci, **P**neumococci, **M**eningococci, **G**onococci, **E**scherichia coli, **P**seudomonas, **A**ctinomycosis.

#### Pathogenesis
1. **Ascending Infection (*Outside Sources*)**: Most bacterial pathogens ascend from the lower genital tract (cervix and vagina) through the endometrial cavity to reach the Fallopian tubes. 
2. **Haematogenous Spread**: [[Tuberculosis]] of the female genital tract typically manifests as tuberculous salpingitis and endometritis. The tubercle bacilli generally reach the tubes via the bloodstream from a primary focus, such as the lungs (*Outside Sources*). 

> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of ascending infection vs. haematogenous spread in the development of salpingitis

#### Systemic and Local Pathological Features
*   **Haematological Response**: Acute salpingitis provokes a strong systemic inflammatory response, presenting with marked neutrophilia in the peripheral blood.
*   **Microscopic Features of Tuberculous Salpingitis**: Histological examination reveals classic tuberculous granulomas. These are composed of aggregates of epithelioid macrophages along with multinucleated Langhans giant cells.

#### Supplementary Morphological Features *(Outside Sources)*
*   **Gross Appearance**: 
    *   *Acute Salpingitis*: The Fallopian tubes appear swollen, hyperaemic, and oedematous. The lumen often fills with a purulent exudate, a condition termed pyosalpinx.
    *   *Chronic Salpingitis*: Repeated inflammation leads to fibrosis, blunting of the tubal plicae, and fusion of the fimbriae. If the fimbriated end seals, fluid can accumulate, converting the tube into a cystic, translucent structure known as a hydrosalpinx.
*   **Microscopic Appearance**: 
    *   *Acute*: The tubal mucosa is heavily infiltrated by [[Leukocyte Classification#Neutrophils|neutrophils]], with marked vascular congestion and oedema. 
    *   *Chronic*: The inflammatory infiltrate shifts to [[lymphocytes]] and plasma cells, accompanied by extensive [[fibrosis]] and scarring of the mucosal folds.

#### Complications and Sequelae
1. **Peritoneal Spread**: Infections of the Fallopian tube can easily spill over into the surrounding structures. For instance, tuberculous salpingitis can spread directly into the peritoneal cavity, resulting in tuberculous peritonitis. Similarly, acute pyogenic infections can cause generalized [[peritonitis]].
2. **[[Tubo-ovarian abscess]] (*Outside Sources*)**: The purulent exudate may involve the adjacent ovary, forming a large, painful inflammatory mass.
3. **Infertility and [[Ectopic Pregnancy]] (*Outside Sources*)**: Chronic scarring and fusion of the tubal plicae create blind pouches and narrow the lumen. This impedes the normal transit of the fertilized ovum, drastically increasing the risk of tubal ectopic pregnancy or causing complete tubal factor infertility.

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
