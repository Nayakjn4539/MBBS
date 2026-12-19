---
status: pending
tags: []
subject: Pediatrics
topic: Developmental And Behavioural Disorders
up: 30
---


# Munchausen Syndrome by Proxy (MSBP)

### Definition and Nomenclature
*   **Munchausen Syndrome by Proxy** (MSBP), now more commonly and officially referred to as **Fabricated or Induced Illness (FII)** or **Meadow's Syndrome**, is a severe and potentially fatal form of **child abuse**.
*   It is defined as a disorder in which a parent or caregiver deliberately fabricates, exaggerates, or actively induces signs and symptoms of physical or mental illness in a child under their care.
*   The child is persistently brought to medical attention with a story of grave illness, often resulting in numerous, unnecessary, intrusive, and expensive medical investigations or treatments.

### Profile of the Perpetrator
*   The perpetrator is usually the **mother** or primary caregiver.
*   They often exhibit underlying **personality disorders** or psychopathology.
*   The primary motivation is typically psychological: to gain attention, sympathy, or validation from the relationships formed with healthcare providers or family members by playing the role of a dedicated, competent, and caring parent of a chronically sick child.
*   Paradoxically, the caregiver is often very cooperative with medical staff, adapts exceptionally well to hospital ward routines, appears excessively attentive and cheerful, and is highly reluctant to leave the child's bedside.

### Clinical Presentations and Methods of Fabrication
Presentations can be extremely varied and bizarre, involving multiple organ systems. Common methods and presentations include:
*   **[[Seizures]] and Cyanosis**: Deliberately produced by the caregiver partially suffocating the child.
*   **Non-accidental poisoning**: Administration of inappropriate or toxic substances such as massive amounts of table salt, laxatives, insulin, or illicit drugs like methadone.
*   **Bleeding**: Contaminating the child’s urine, stool, or vomit specimens with the mother's own blood to simulate [[haematuria]] or gastrointestinal haemorrhage.
*   **Sudden infant death**: The condition may present as near-miss sudden infant death or unfortunately culminate in fatality.

### Red Flags and When to Suspect FII
A high index of suspicion is required as making this diagnosis is extremely difficult and often delayed. The diagnosis should be considered when evaluating the following "red flags":
*   **Inconsistent Symptoms**: A gross mismatch or incongruity between the severe symptoms described by the parent and the objective clinical findings (e.g., the child looks remarkably well despite reports of a grave illness).
*   **Temporal Association**: Acute symptoms and signs occur *only* in the presence of the parent/caregiver and abruptly cease when the child is separated from the perpetrator.
*   **Treatment Failure**: Poor or illogical response to standard medical treatments and interventions.
*   **Unexplained Illness**: Persistent, recurrent, or prolonged illness that baffles multiple specialists and cannot be explained by known pathology.
*   **Migrating Symptoms**: Development of new, different symptoms just as the previous ones resolve, or over time.
*   **Suspicious History**: A family history of unexplained illnesses, exaggerated catastrophes, multiple hospitalizations, or unexplained sibling deaths.
*   **Caregiver Behavior**: The parent vehemently denies knowledge of the aetiology, cannot be reassured by negative test results, restricts the child's activities inappropriately, or provides erroneous/misleading information.

### Diagnosis and Management
*   **Detailed Chronology**: The cornerstone of investigation is compiling an exhaustive, detailed chronological record of the child's entire medical history from all available sources to identify patterns of abuse and discrepancies.
*   **Separation Test**: Observing the cessation of signs and symptoms when the child is physically separated from the suspected caregiver provides strong diagnostic evidence.
*   **Multidisciplinary Approach**: Management necessitates a highly coordinated approach involving pediatricians, child psychiatry, social services, and the police to ensure a detailed assessment and the safety of the child.
*   **Child Protection**: The primary and immediate goal is to make the child safe from harm. This often requires legally separating the child from the offending caregiver via child protection orders. Siblings must also be evaluated and kept safe.
*   **Caregiver Intervention**: Once confronted and separated, the offending caregiver requires intensive psychotherapy and adult psychiatric intervention, as confronting the dissociation mechanism can mobilize severe depressive feelings and decompensation.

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
