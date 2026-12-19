---
status: pending
tags: []
subject: Forensic Medicine
topic: Forensic Psychiatry
up: 171.9
Date: 2026-03-25
Time: 01:15
video link:
---

# **MENTAL HEALTH ACT, 1987 & MENTAL HEALTHCARE ACT, 2017**

The Mental Health Act 1987 was enacted to consolidate and amend the law relating to the treatment and care of mentally ill persons, making better provisions with respect to their property and affairs. It came into force on 1st April 1993, repealing the outdated Indian Lunacy Act of 1912. It has since been superseded by the progressive Mental Healthcare Act 2017.

### **Changes in Terminology (1987 Act)**
The 1987 Act brought significant dignity to psychiatric patients by replacing stigmatizing terms used in the 1912 Lunacy Act.

| Old Term (Lunacy Act 1912) | New Term (Mental Health Act 1987) |
| :--- | :--- |
| Lunatic / Insane | **Mentally ill person** |
| Mental Hospital / Asylum | **Psychiatric hospital / Psychiatric nursing home** |
| Criminal Lunatic | **Mentally ill prisoner** |

**Definition of a Mentally Ill Person (1987 Act):** 
A person who is in need of treatment by reason of any mental disorder *other than mental retardation*.

---

### **Procedures for Admission into a Psychiatric Hospital (1987 Act)**
The Act outlines various methods by which a patient can be admitted to a psychiatric facility:

1. **Admission on Voluntary Basis:** 
   * A major person (or guardian of a minor) who considers themselves mentally ill can request admission. 
   * The medical officer-in-charge conducts an inquiry within 24 hours and admits the patient if treatment is deemed necessary.
   * The patient must possess **"Insight"** (recognition of their own mental problem).
2. **Admission Under Special Circumstances:**
   * For patients unable to express willingness (lack of insight). 
   * Requires an application by a relative/friend accompanied by **two medical certificates** (one must be from a Government medical officer).
   * The patient can be admitted for up to 90 days.
1. **Reception Order on Application:**
   * An application is made to a Magistrate by the medical officer-in-charge, a spouse, or a relative.
   * The Magistrate examines the petition and two medical certificates (issued within 10 days of application).
   * If satisfied, the Magistrate issues a Reception Order valid for **30 days**.
4. **Reception Order on Production before Magistrate:**
   * A police officer can arrest a *wandering* (aimless) or *dangerous* mentally ill person and produce them before a Magistrate. 
   * Upon medical examination and satisfaction, a Reception Order is passed.
5. **Admission after Judicial Inquisition:**
   * For a mentally ill person possessing property, the District Court may order an inquisition upon a relative's application to protect the patient's estate.
6. **Admission of a Mentally Ill Prisoner:** 
   * A mentally ill prisoner or undertrial can be admitted via an order from an appropriate authority.
7. **Admission of an Escaped Mentally Ill Person:**
   * An escaped patient can be retaken by any police officer or hospital staff and readmitted.

**Observation Limit:** An alleged mentally ill patient may be kept under observation by a psychiatrist with a Magistrate's order for up to 10 days, extendable up to a maximum of **30 days** if a diagnosis cannot be reached.

---

### **Restraint and Discharge (1987 Act)**
<u>**Immediate Restraint:**</u>
Can be done immediately by attendants (safely locking in a room) for an insane person who is,:
* Dangerous to himself or others.
* Wastefully spending his or others' property.
* Suffering from delirium or delirium tremens.

<u>**Discharge:**</u>
* **Voluntary patients** must be discharged within 24 hours of receiving a request, unless a medical board determines that further treatment is required (not exceeding 90 days at a time).
* Patients admitted on a relative's application or a reception order are discharged when the applicant applies in writing to the medical officer, or upon a Magistrate's inquiry.

---

### **THE MENTAL HEALTHCARE ACT, 2017**
This is a modern, rights-based legislation that completely overhauled mental health laws in India, focusing heavily on patient autonomy and human rights. 

**Key Provisions of the 2017 Act:**
* **Definition Exclusions:** Drug intoxication is explicitly excluded from the definition of mental illness.
* **Advance Directive (AD):** Patients can legally direct how they wish to be treated (or not treated) for mental illness in the future and can nominate a representative (NR) to make decisions on their behalf.
* **Emergency Treatment:** Any Registered Medical Practitioner (RMP) can initiate emergency treatment for up to **72 hours** if there is a threat to the patient's self, others, or property.
* **Independent vs. Supported Admission:** Replaces the old admission types. "Independent admission" is requested by the patient, while "Supported admission" is for persons with high support needs (applied by NR, requires 2 independent examinations).

#### **Prohibited Procedures in the 2017 Act**
The act strictly bans inhumane practices historically used in asylums. 

> **💡 Mnemonic to remember Prohibited Procedures:**
> **"C U T E S"**
> * **C**haining of mentally ill persons.
> * **U**niforms (forcing patients to wear institutional uniforms).
> * **T**onsuring (compulsory shaving of the head).
> * **E**lectroconvulsive Therapy (ECT): Prohibited without the use of muscle relaxants and anesthesia, and strictly prohibited for minors.
> * **S**terilization of men or women intended as a treatment for mental illness.

---

### **Medicolegal Aspects & Autopsy Considerations**

**Decriminalization of Suicide (2017 Act)**
* Attempt to commit suicide is traditionally punishable under Section 309 IPC / BNS.
* However, the Mental Healthcare Act 2017 mandates that any person who attempts suicide shall be presumed to be under **severe stress**, and shall *not* be tried or punished.
* Note: *Abetment* to suicide (Section 306 IPC / BNS) remains a punishable offense. 

**Autopsy Findings in Psychiatric Custodial/Suicidal Deaths**
* In cases of suspected suicidal death or death within a psychiatric hospital (custodial death), a Magistrate's inquest is mandatory.
* A [[Psychological autopsy]] may be performed, involving interviews with family and friends to reconstruct the deceased's mental state before death.
* Autopsy findings are usually nonspecific or relate to the mode of death (e.g., hanging, poisoning). In deaths involving severe agitation (like [[Barbiturates and Benzodiazepines|delirium tremens]] or excited delirium), findings may include rhabdomyolysis or cardiac arrest markers. 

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
