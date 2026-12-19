---
status: pending
tags: []
subject: Obstetrics
topic: Population Dynamics And Control Of Conception
up: 260
---

# Transcervical Sterilization

Transcervical sterilization is a minimally invasive, non-incisional method of [[female sterilization]] accessed via the natural anatomical route of the [[vagina]] and cervix. It relies on the hysteroscopic placement of occlusion devices or the instillation of sclerosing agents into the proximal [[fallopian tubes]] to produce a permanent mechanical or inflammatory blockade, thereby preventing [[fertilization]].

#### Methods of Transcervical Sterilization

Various techniques have been developed to achieve tubal occlusion without the need for laparoscopy or [[Septic Abortion#Laparotomy|laparotomy]]. 

| Method / Device | Mechanism of Action | Current Status / Notes |
| :--- | :--- | :--- |
| **Essure device** | A flexible microinsert consisting of a stainless steel inner coil and a nickel-titanium (Nitinol) expanding outer coil with polyethylene terephthalate (PET) fibers. It incites a chronic inflammatory response resulting in localized tissue fibrosis and occlusion. | The most widely referenced hysteroscopic device. |
| **Adiana system** | Uses low-level radiofrequency energy to create a superficial lesion in the tubal ostium, followed by the placement of a porous silicone elastomer matrix to stimulate tissue ingrowth. | Another form of hysteroscopic sterilization. |
| **Quinacrine pellets** | Chemical sclerosing agents inserted transcervically to induce inflammation and scarring of the tubal lumen. | Used primarily in specific international trials (e.g., Vietnam); largely historical or restricted use. |

#### Patient Selection and Pre-Procedure Counseling
*   **Ideal Candidates**: Women desiring permanent, irreversible [[Human Immunodeficiency Virus#Contraception|contraception]] who wish to avoid abdominal incisions or general anesthesia. It is heavily favored in patients with morbid obesity or severe cardiopulmonary disease where laparoscopy poses high surgical risks.
*   **Counseling**: Patients must be counseled that the procedure is permanent. Although tubal reanastomosis is sometimes attempted, it is exceedingly difficult after hysteroscopic sterilization; in vitro fertilization (IVF) is typically required if fertility is desired later.

#### The Essure Procedure: Step-by-Step
The placement of the Essure permanent birth control system is an outpatient office procedure that does not require incisions.

1.  **Preparation**: The patient is placed in the dorsal lithotomy position. Local anesthesia (such as a paracervical block) or conscious sedation is administered. 
2.  **Hysteroscopy**: A hysteroscope is introduced through the cervical canal into the uterine cavity under direct vision, using a physiological distension medium (e.g., normal saline).
3.  **Identification**: The bilateral tubal ostia are identified.
4.  **Insertion**: The Essure device is passed through the operating channel of the hysteroscope on the end of a slender delivery wire.
5.  **Deployment**: The microinsert is guided into the tubal opening and advanced into the proximal tube. An outer sheath is retracted, releasing the outer expanding coils, which anchor the device firmly into the interstitial portion of the fallopian tube. 
6.  **Confirmation**: The delivery wire is detached. Correct placement is confirmed visually; ideally, **three to eight end coils** of the microinsert should remain visible trailing into the uterine cavity, with the remainder seated safely within the fallopian tube. The procedure is then repeated on the contralateral side.

> [!warning] Diagram Alert
> illustration showing the insertion of the Essure microinsert into the interstitial portion of the fallopian tube via a hysteroscope, with 3 to 8 coils protruding into the uterine cavity

#### Post-Procedure Management and Follow-up
*   **Alternative Contraception**: Transcervical sterilization is *not* immediately effective. The required tissue fibrosis takes time to fully occlude the tubes. A reliable backup contraceptive method (e.g., [[barrier methods]] or [[oral contraceptives]]) must be strictly utilized for **3 months** post-procedure.
*   **Confirmation of Occlusion**: At the 3-month mark, a confirmation test must be performed to document complete bilateral tubal occlusion and proper device placement. A [[hysterosalpingography]] (HSG) or specialized pelvic ultrasonography is generally used. Once complete occlusion is verified, alternative contraception can be discontinued.

#### Advantages
*   No abdominal incisions, eliminating the risk of incisional hernias or abdominal wound infections.
*   Can be performed rapidly under local anesthesia in an outpatient setting.
*   Rapid recovery time and quick return to normal daily activities.
*   Avoids the risks associated with general anesthesia and pneumoperitoneum (required for laparoscopic sterilization).

#### Complications and Risks
Although minimally invasive, the procedure carries distinct risks:
*   **Intraoperative**: Failure to access or successfully catheterize one or both tubes, [[uterine perforation]], or tubal perforation.
*   **Postoperative Pain**: Patients may experience persistent pelvic cramping or chronic pain.
*   **Device Migration**: The microinserts can be expelled into the uterine cavity or migrate into the peritoneal cavity.
*   **Pregnancy Risks**: If sterilization fails, there is a significantly increased relative risk of an [[ectopic pregnancy]]. 
*   **Infection**: Risk of [[pelvic inflammatory disease]] if pre-existing cervicovaginal infections are carried into the upper tract during the procedure.

***

**Mnemonic to remember the benefits of Transcervical Sterilization:**
**NO SCAR**
**N**o incisions needed 
**O**ffice-based procedure 
**S**edation (local/conscious) is sufficient 
**C**ost-effective 
**A**voids general anesthesia 
**R**apid recovery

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
