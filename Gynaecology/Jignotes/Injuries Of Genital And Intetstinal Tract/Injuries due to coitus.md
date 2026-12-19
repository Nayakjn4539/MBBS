---
status: pending
tags: []
subject: Gynaecology
topic: Injuries Of Genital And Intetstinal Tract
up: 262
---

### Injuries due to Coitus

Injuries sustained during **sexual intercourse** (coitus) can range from minor abrasions to severe, life-threatening hemorrhage. While the female genital tract is designed to accommodate intercourse, trauma can occur due to disproportion, lack of lubrication, forceful entry, or underlying pathology.

#### Etiology and Predisposing Factors
Coital injuries typically result from mechanical trauma. Several factors increase the susceptibility of the genital tract to injury:

*   **First Coitus (Defloration):** Rupture of the **[[External Genitalia#Hymen|hymen]]** is physiological, but occasionally the tear may extend into the vaginal wall or involve a blood vessel, leading to profuse bleeding.
*   **Vaginal Atrophy:** In postmenopausal women, hypoestrogenism leads to thinning and dryness of the vaginal mucosa (**atrophic vaginitis**), making it friable and prone to tearing.
*   **Disproportion:** Significant disparity between the size of the penis and the introitus/vagina.
*   **Vaginismus:** Involuntary spasm of pelvic floor muscles can lead to trauma during forced entry.
*   **Operative Scarring:** Previous surgeries like **[[episiotomy]]**, vaginal repair, or radiation therapy can cause stenosis or fibrosis, reducing elasticity.
*   **Postpartum Period:** The tissues are vascular, edematous, and friable, increasing vulnerability.
*   **Sexual Assault:** Forceful or violent intercourse is a major cause of severe genital trauma, including extensive lacerations and non-genital injuries.
*   **Congenital Anomalies:** Presence of a vaginal septum or hypoplasia.

#### Sites of Injury
*   **Hymen:** Commonest site during first intercourse.
*   **Posterior Vaginal Fornix:** This is a classic site for severe coital injury. The posterior vaginal wall is longer than the anterior (9 cm vs 7.5 cm). Forceful thrusting can cause a transverse tear in the posterior fornix, which may extend into the **Pouch of Douglas** (peritoneum).
*   **Lateral Vaginal Walls:** Tears may occur here, often associated with hematoma formation.
*   **Perineum:** Lacerations can occur at the posterior fourchette, similar to obstetric tears.
*   **Cervix:** Rarely involved, but avulsion can occur in cases of severe trauma or precipitous delivery history.
*   **Anal Sphincter/Rectum:** Trauma from anal intercourse can lead to sphincter disruption or **[[rectovaginal fistula]]**.

#### Clinical Features
*   **Pain:** Sudden, sharp pain during intercourse (**[[dyspareunia]]**).
*   **Hemorrhage:**
    *   **Postcoital Bleeding:** The hallmark sign. It can range from spotting to torrential hemorrhage leading to **hemorrhagic shock**.
    *   In cases of **[[Carcinoma of Cervix|cervical cancer]]** or **cervical ectopy**, contact bleeding is a common presentation, which must be differentiated from acute trauma.
*   **Mass:** If a vessel retracts and bleeds internally, a **vulvar hematoma** or paravaginal hematoma may form, presenting as a painful, tense swelling.

#### Diagnosis
*   **History:** A clear history of coitus followed by symptoms is crucial. In cases of assault, detailed documentation and forensic evidence collection are required.
*   **General Examination:** Assess vital signs for evidence of shock (tachycardia, hypotension).
*   **Local Examination:**
    *   **Inspection:** Look for external tears on the vulva, hymen, and perineum.
    *   **Speculum Examination:** Essential to visualize the vagina and cervix. Clots should be removed to identify the bleeding source.
    *   **Per Rectal Examination:** To rule out rectal injury or detect a pelvic hematoma.

> [!warning] Diagram Alert
> sagittal section of female pelvis showing the posterior vaginal fornix and its relation to the Pouch of Douglas, highlighting the risk of perforation

#### Differential Diagnosis for Postcoital Bleeding
It is vital to distinguish traumatic bleeding from pathological causes:
*   **Cervical Cancer**: Friable growth bleeds on touch.
*   **Cervical Ectopy**: Red, velvety area on the cervix.
*   **Cervical Polyps**: Fragile growths extending from the endocervix.
*   **Vaginitis**: Severe inflammation (e.g., Trichomoniasis) can cause spotty bleeding ("strawberry cervix").

#### Management

**1. Resuscitation**
*   If the patient is in shock, secure IV access with wide-bore cannulas.
*   Resuscitate with crystalloids and blood transfusion if necessary.

**2. Surgical Repair**
*   **Minor Tears:** Small lacerations with minimal bleeding may be managed with local pressure or packing.
*   **Suturing:** Active bleeding vessels must be ligated.
    *   Examination Under Anesthesia (**EUA**) is often required for proper visualization and pain control.
    *   Lacerations should be sutured in layers using absorbable sutures (e.g., Vicryl 2-0 or 3-0).
    *   **Vault Tears:** If the posterior fornix is torn, carefully inspect for peritoneal entry. If the peritoneum is breached, laparotomy may be needed to exclude bowel injury and close the defect from above, although vaginal closure is often possible if no visceral injury exists.

**3. Hematoma Management**
*   **Small Hematomas (<5 cm):** Conservative management with ice packs and analgesics.
*   **Large/Expanding Hematomas:** Incision and drainage (I&D). The clot is evacuated, and bleeding vessels are ligated. If hemostasis is difficult, the cavity can be packed.

**4. Sexual Assault Cases**
*   Follow specific protocols for evidence collection, prophylactic antibiotics (for STIs), emergency contraception, and psychological support.

**5. Post-Procedure Care**
*   **Antibiotics:** Prophylactic broad-spectrum antibiotics.
*   **Abstinence:** Sexual abstinence is advised for 4–6 weeks to allow complete healing.
*   **Lubrication:** Counseling on the use of lubricants for future intercourse, especially in cases of vaginal atrophy.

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
