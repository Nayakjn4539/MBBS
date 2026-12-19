---
status: pending
tags: []
subject: Pediatrics
topic: Cns Diseases
up: 421
---

# Chorea

### Definition and Characteristics of Chorea
Chorea is a movement disorder originating from the extrapyramidal system, specifically involving lesions in the [[basal ganglia]]. It is characterized by rapid, random, non-rhythmic, non-stereotyped, and quasi-purposive involuntary movements that are superimposed on voluntary movements. 

*   The movements often migrate from one limb to another or from one side of the body to the other, giving the patient an appearance of continuous restlessness. 
*   It may be accompanied by [[athetosis]] (slow, writhing, distal movements), forming a mixed pattern known as choreoathetosis. 

**Classic Clinical Signs of Chorea:**
*   **Milkmaid's grip**: When the patient is asked to grasp the examiner's fingers, the grip continuously tightens and relaxes irregularly.
*   **Jack-in-the-box tongue**: The inability to keep the tongue continuously protruded; the tongue darts in and out of the mouth involuntarily.
*   **Gait and Posture**: The gait is awkward, clumsy, and dancing-like. The child frequently drops held objects.
*   **Hypotonia**: The muscles are often soft and poorly toned.

---

### Etiology of Chorea in Children

The causes of childhood chorea are diverse, ranging from post-infectious and autoimmune processes to inherited metabolic defects.

| Category | Specific Causes and Conditions |
| :--- | :--- |
| **Systemic & Autoimmune Disorders** | Sydenham's chorea (most common acquired cause), [[Systemic Lupus Erythematosus]] (SLE), [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]. |
| **Infectious & Post-infectious** | Sequelae of [[Acute Bacterial Meningitis\|meningoencephalitis]] (e.g., [[Japanese encephalitis]], [[tuberculous meningitis]]). |
| **Inherited & Metabolic Defects** | Wilson disease, Glutaric aciduria, Benign familial chorea, Huntington chorea, [[Ataxia telangiectasia]], [[Lesch-Nyhan syndrome]], Fahr disease, [[Abetalipoproteinemia]]. |
| **Perinatal Brain Insult** | [[Cerebral palsy]] (specifically dyskinetic cerebral palsy / extrapyramidal cerebral palsy secondary to [[perinatal asphyxia]] or [[Pre-Hepatic Jaundice\|kernicterus]]). |
| **Drugs & Toxins** | [[Anticonvulsants]] (e.g., phenytoin), [[Oral contraceptives]], Antiemetics, Theophylline. |
| **Vascular Disease** | [[Stroke and Rheumatic Heart Disease\|Stroke]], Moyamoya disease. |
| **Neoplastic** | Brain tumors involving the basal ganglia. |

**Mnemonic to remember the major causes of Chorea:** **CHOREA**
*   **C** - Cerebral palsy (Dyskinetic) / Connective tissue disorders (SLE)
*   **H** - Huntington chorea / Hyperthyroidism
*   **O** - Oral contraceptives / Other drugs
*   **R** - [[Rheumatic fever]] (Sydenham's chorea)
*   **E** - [[Arboviral Encephalitis|Encephalitis]] (post-infectious)
*   **A** - Amino acidopathies / Metabolic (Wilson disease, Glutaric aciduria)

---

### Sydenham's Chorea (St. Vitus Dance / Rheumatic Chorea)

Sydenham's chorea is the most common acquired chorea in childhood and represents a major manifestation of [[Acute Rheumatic Fever]] (ARF). It is the only major rheumatic manifestation that can recur in the same child multiple times without the development of other new acute rheumatic features. 

#### Pathogenesis
It is an immune-mediated disorder triggered by a preceding infection with Group A Beta-Hemolytic Streptococcus (GABHS). Molecular mimicry occurs where antibodies directed against the streptococcal antigens cross-react with neuronal antigens in the basal ganglia (specifically the [[putamen]] and [[globus pallidus]]). 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Sydenham's chorea, starting from GABHS pharyngitis, leading to molecular mimicry, antibody cross-reactivity with the basal ganglia, and culminating in the clinical manifestation of chorea.

#### Clinical Features
The onset is usually insidious or subacute and primarily affects children aged 5 to 15 years, with a marked predilection for females. It is a late manifestation of ARF, typically appearing 3 to 6 months after the initial streptococcal pharyngitis. By the time it appears, other signs of acute inflammation have usually subsided.

*   **Involuntary Movements**: Purposeless, non-repetitive jerky movements. It may be unilateral (hemichorea) or generalized. Stress and excitement exacerbate the chorea, while sleep abolishes it.
*   **Hypotonia**: The child may be profoundly hypotonic, sometimes leading to a bedbound state (chorea paralytica).
*   **Incoordination**: Fine motor skills deteriorate. Handwriting becomes clumsy, and the child struggles with simple tasks like doing up buttons or picking up a coin.
*   **Mental Upset and Emotional Lability**: Often an early sign. Children may exhibit crying spells, inappropriate laughing, deterioration in schoolwork, and in rare severe cases, confusion or mania (chorea insaniens). 

#### Investigations
*   Because it is a late manifestation, the ESR (ESR) and Antistreptolysin O titer (ASO) may have already returned to normal limits by the time chorea presents. 
*   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI)**: T2-weighted brain MRI may show increased signal intensity in the putamen and globus pallidus. These radiographic changes typically resolve with clinical recovery.
*   **Echocardiography**: Must be performed to rule out subclinical rheumatic carditis, which frequently co-exists with chorea.

#### Management and Prognosis
The disease is typically self-limiting and resolves gradually over a course of 2 to 6 weeks, though it may occasionally last for 3 to 4 months or up to a year. 

**1. Supportive Care:**
*   Reassurance of the child and parents regarding the self-limiting nature of the condition.
*   Rest in a quiet, low-stimulus environment to minimize exacerbation of movements.

**2. Infection Prophylaxis:**
*   Despite being a late manifestation, patients must be started on secondary prophylaxis for Acute Rheumatic Fever using Benzathine penicillin (or oral Penicillin V/[[Erythromycin]]) to prevent recurrent streptococcal infections and subsequent cardiac damage.

**3. Pharmacological Control of Movements (Symptomatic Therapy):**
Anti-inflammatory agents and steroids are generally less effective for the choreiform movements themselves (though steroids may be used in severe/refractory cases). The mainstay of symptomatic management involves medications that suppress dopaminergic activity or enhance GABAergic activity:
*   **Haloperidol** or **[[Pimozide]]** (Dopamine receptor antagonists)
*   **[[Sodium valproate]]** or **[[Carbamazepine]]** (Anticonvulsants)
*   **Diazepam** or **Clonazepam** (Benzodiazepines for sedation and muscle relaxation)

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
