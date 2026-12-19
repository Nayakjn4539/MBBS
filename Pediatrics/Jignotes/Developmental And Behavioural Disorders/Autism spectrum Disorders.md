---
status: pending
tags: []
subject: Pediatrics
topic: Developmental And Behavioural Disorders
up: 23
---
# Autism spectrum Disorders

### **Autism Spectrum Disorder (ASD)**

Autism spectrum disorder (ASD) is a pervasive neurodevelopmental disorder characterized by a qualitative impairment in social behavior, deficits in communication skills (both verbal and non-verbal), and the presence of stereotypic and restrictive behavioral patterns. The onset of these key features typically occurs early in the developmental period, usually before 3 years (or 30 months) of age. 

#### **Epidemiology**
*   The estimated global prevalence of Autism spectrum disorder is 1–2%.
*   It exhibits a strong male predominance. 

#### **Etiopathogenesis and Risk Factors**
The exact pathogenesis of autism is not completely understood, but it is highly heritable and involves multiple interacting genes. Pathological mechanisms include abnormalities in neural connectivity, neuronal migration, dendritic and synaptic morphology, and the functioning of mirror neurons. A widely regarded psychological theory suggests affected children lack a "theory of mind"—the understanding that others have separate points of view, making interpersonal relationships confusing.

*Note: Being a "bad parent" is never a cause of autism. Additionally, despite past controversies, there is overwhelming evidence that the MMR vaccine does not cause autism.*

**Table 1: Etiological and Risk Factors for Autism Spectrum Disorder**
| Category | Specific Factors |
| :--- | :--- |
| **Prenatal Factors** | Monozygotic twins, siblings with ASD, maternal drug exposure. |
| **Genetic & Syndromic Causes** | Accounts for ~10% of cases. Includes [[Genetic Disorders\|Fragile X syndrome]], [[Tuberous sclerosis]], and [[Angelman syndrome]]. |
| **Perinatal Factors** | [[Perinatal asphyxia]], Neonatal hyperbilirubinemia, Very low birth weight (VLBW), Small for gestational age (SGA), and Intraventricular hemorrhage (IVH). |
| **Metabolic Disorders** | [[Phenylketonuria]], [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]. |
| **Congenital Infections** | [[Cytomegalovirus#Cytomegalovirus\|Cytomegalovirus]] (CMV), [[Rubella]], and other congenital diseases. |

#### **Clinical Features**
The clinical presentation falls on a spectrum, with severe cases displaying the classic "autistic triad" and milder cases showing overlapping autistic traits. 

**1. Impaired Social Functioning**
*   Failure to interact meaningfully with peers or parents.
*   Lack of empathy and impaired social/emotional reciprocity.
*   Impairment of eye-to-eye contact and lack of social smiling or waving goodbye.
*   Tendency to treat people as inanimate objects.

**2. Impaired Communication**
*   Delayed or absent speech development.
*   If speech develops, it is often characterized by echolalia (meaningless repetition of words/phrases), pronoun reversal (referring to oneself as "you" or "he"), and litany speech.
*   Inability to use abstract terms.
*   Absence of non-verbal communication, such as pointing or gesticulation.

**3. Repetitive and Restricted Behaviors**
*   Extreme resistance to change (e.g., getting highly distressed by a new route to the shops).
*   Catastrophic rage reactions triggered by minor environmental changes.
*   Development of rigid daily routines and rituals.
*   Intense, restricted "obsessions" with specific subjects (e.g., tractors, road traffic signals, or colors of cars) to the exclusion of imaginative play.

**4. Stereotyped Movements**
*   Flapping, rocking, clapping, and spinning.
*   Tiptoe walking.
*   Preoccupation with specific parts of the body.

#### **Comorbid Conditions**
Children with ASD frequently present with associated medical and psychiatric comorbidities:
*   Intellectual disability / cognitive impairment (ranging from profound disability to superior intelligence).
*   [[Seizures]] / Epilepsy.
*   Feeding problems and sleep disturbances.
*   Behavioral problems including aggression, impulsivity, and [[Attention deficit hyperactivity disorder]] (ADHD).

#### **Subtypes within the Spectrum**
*   **Asperger's syndrome:** A sub-group of ASD characterized by marked social impairment and behavioral rigidity, but with normal intelligence and without significantly impaired language or speech skills. Affected individuals may even show gifted intelligence in areas like math, art, or music.
*   **Atypical autism:** Children exhibiting marked autistic features who do not strictly fulfill criteria for classic autism, often seen concurrently with learning disabilities.

#### **Diagnosis and Assessment**
The diagnosis of ASD is clinical and primarily based on history and observation. 
*   **DSM-5 criteria:** Requires the child to fulfill a minimum number of symptoms across two consolidated domains: 1) Social interaction and communication, and 2) Restricted and repetitive behaviors.
*   **Screening:** The Modified Checklist for Autism in Toddlers (M-CHAT) score is commonly used to screen suspected patients. 
*   **Differential Diagnosis:** It is crucial to evaluate the child's hearing to rule out primary Hearing impairment as the cause of speech delay and social withdrawal. Other mimics include Global developmental delay, [[Specific learning disability]], and severe Psychosocial deprivation. 

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step diagnostic approach starting from screening with M-CHAT, ruling out hearing impairment via audiometry, and culminating in multidisciplinary management of Autism Spectrum Disorder

#### **Management and Intervention**
Management heavily relies on early diagnosis and a multidisciplinary, interagency approach involving pediatricians, clinical psychologists, speech and language therapists, special educators, and specialist nurses.

**1. Behavioral and Educational Intervention**
*   Intervention programs tailored to the child's developmental needs.
*   Special education focusing on building language through visual or tactile routes.
*   Parental training, counseling, and emotional support groups.

**2. Pharmacotherapy**
Drugs have a limited but specific role in managing distressing comorbidities. There is no biological cure for the core deficits of autism.
*   **Antipsychotics** (e.g., [[Risperidone]], [[Olanzapine]]): Indicated for severe anxiety, aggression, and repetitive self-injurious behavior.
*   **Methylphenidate:** Used to manage severe inattention, hyperactivity, and impulsivity.
*   **Alpha-2 agonists** (e.g., Clonidine, Atomoxetine): Indicated for managing hyperactivity.
*   **[[Melatonin]]:** Administered for severe sleep-related problems.
*   **Iron supplements:** Prescribed if a concurrent iron deficiency is documented.

#### **Prognosis**
The prognosis varies widely depending on the severity of the symptoms and associated cognitive impairments. The acquisition of good expressive language by the age of 5 years generally indicates a more favorable and reasonable prognosis. Conversely, outcomes are typically poorer in children who have a concurrent severe learning disability.

---
**Mnemonic for ASD Core Features:**
**A** - Aloneness (Impaired social interaction)
**U** - Unusual routines (Resistance to change)
**T** - Tiptoe walking and stereotyped movements (flapping, rocking)
**I** - Impaired speech (Echolalia, pronoun reversal)
**S** - Sensory sensitivities & Special restricted interests
**M** - M-CHAT for screening / Male predominance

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
