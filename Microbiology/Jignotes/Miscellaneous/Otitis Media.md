---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 623
---

# Otitis Media

### Definition and Clinical Significance
Otitis media is an inflammatory infection characterized by the presence of fluid in the [[middle ear]] accompanied by acute signs of illness. It predominantly occurs in young children and is one of the most frequent diagnoses in pediatric medicine, accounting for almost one-third of all antibiotic prescriptions for children.

> [!warning] Diagram Alert
> Anatomy of the middle ear showing fluid accumulation and inflammation behind the tympanic membrane in a pediatric patient

### Etiology
The causative agents of otitis media vary depending on whether the infection is acute or chronic. The disease frequently follows a viral upper respiratory infection, which predisposes the individual to secondary bacterial invasion of the pulmonary parenchyma or middle ear.

#### Acute Otitis Media (AOM)
The top three bacterial pathogens are responsible for the vast majority of acute bacterial otitis media cases.

| Rank/Category | Causative Agent | Important Notes |
| :--- | :--- | :--- |
| **Most Common (1st)** | *Streptococcus pneumoniae* | Responsible for ~33% of cases in children. |
| **Second Most Common** | *[[Haemophilus influenzae]]* | Often contiguous spread from the respiratory tract. |
| **Third Most Common** | *[[Moraxella catarrhalis]]* | Common bacterial cause in children. |
| **Other Bacteria** | *[[Streptococcus pyogenes]]* (Group A) <br> *[[Staphylococcus aureus]]* <br> *[[Pseudomonas aeruginosa]]* | Less frequent but significant bacterial pathogens. |
| **Atypical Bacteria** | *[[Mycoplasma pneumoniae]]* | Known to cause nonpurulent otitis media. |
| **Viruses** | *[[Respiratory syncytial virus]]* (RSV) <br> *[[Influenza virus]]* | Viral infections often precede or coinfect with bacterial agents. |

> **Mnemonic for the Top 3 Causes of Acute Otitis Media:**
> **S**ome **H**ear **M**icrobes
> **S** = *Streptococcus pneumoniae*
> **H** = *Haemophilus influenzae*
> **M** = *Moraxella catarrhalis*

#### Chronic Otitis Media
*   **Most Common:** Anaerobic bacteria (often in mixed flora infections). 

### Pathogenesis
The infection typically originates in the [[upper respiratory tract]]. Pathogens establish colonization on the respiratory mucosa (often aided by viral infections that damage ciliary action or alter the epithelium) and subsequently migrate continuously through the [[Eustachian tube]] to the middle ear space. Here, bacterial replication induces a strong [[Termination of Acute Inflammatory Response|inflammatory response]], leading to leukocyte infiltration, fluid leakage, and the accumulation of a purulent exudate (pus).

### Clinical Manifestations
The clinical presentation of otitis media ranges from localized ear complaints to generalized systemic symptoms of illness. 

**Local Ear Symptoms:**
*   Earache (otalgia)
*   Middle ear effusion (fluid accumulation)
*   [[Hearing loss]]
*   [[Vertigo]]
*   Ear fullness

**Systemic / Nonspecific Symptoms:**
*   [[Fever]]
*   Irritability (especially in infants who cannot verbalize ear pain)
*   Headache
*   Apathy and anorexia
*   [[Vomiting]] and [[Epidemiology & control of acute diarrheal disease|diarrhea]]

### Complications
Even with appropriate antimicrobial therapy, the middle ear fluid may persist for weeks to months after the acute signs of illness resolve. 
*   **Developmental Delays:** Whenever fluid fills the middle ear space, there is a degree of hearing loss. If prolonged, this can lead to severe developmental issues in a growing child, including delays in speech development, language skills, and overall cognitive abilities.
*   **Contiguous Spread:** If left unchecked, the infection can spread to nearby structures causing mastoiditis or potentially cross the Blood-Brain Barrier leading to bacterial meningitis.

### Treatment
Management focuses on eradicating the bacterial pathogen and relieving symptomatic discomfort.

| Pathogen Focus | Typical Pharmacological Therapy |
| :--- | :--- |
| **Empiric / General AOM** | [[Amoxicillin]] is commonly a first-line agent (though specifics depend on local resistance patterns). |
| *Haemophilus influenzae* | Trimethoprim-sulfamethoxazole (TMP-SMX), or ampicillin-clavulanate, or cefotaxime/ceftriaxone. |
| *Mycoplasma pneumoniae* | Macrolides (e.g., [[azithromycin]], [[erythromycin]]) or [[doxycycline]] (note age restrictions for tetracyclines). |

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
