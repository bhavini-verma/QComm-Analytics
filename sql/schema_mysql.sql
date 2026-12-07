-- QComm-Analytics: MySQL schema
CREATE DATABASE IF NOT EXISTS quickcommerce_iq CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE quickcommerce_iq;

CREATE TABLE apps (
  app_id      INT PRIMARY KEY AUTO_INCREMENT,
  app_name    VARCHAR(50)  NOT NULL UNIQUE,
  package_id  VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE reviews (
  review_id        VARCHAR(64) PRIMARY KEY,          -- Play Store reviewId
  app_id           INT NOT NULL,
  content          TEXT,                             -- original text, never edited
  score            TINYINT NOT NULL CHECK (score BETWEEN 1 AND 5),
  thumbs_up        INT DEFAULT 0,
  review_at        DATETIME NOT NULL,
  review_month     CHAR(7) NOT NULL,                 -- e.g. 2026-10
  app_version      VARCHAR(30),
  collected_with   VARCHAR(5) NOT NULL,              -- en, hi, ta, ...
  word_count       INT,
  same_text_count  INT,
  non_latin_script BOOLEAN,
  FOREIGN KEY (app_id) REFERENCES apps(app_id),
  INDEX idx_app_month (app_id, review_month),
  INDEX idx_score (score)
);

CREATE TABLE themes (              -- the 11 complaint/praise themes
  theme_id   INT PRIMARY KEY AUTO_INCREMENT,
  theme_name VARCHAR(60) NOT NULL UNIQUE
);

CREATE TABLE review_themes (       -- one review can have many themes
  review_id  VARCHAR(64),
  theme_id   INT,
  sentiment  VARCHAR(10),          -- Positive / Negative / Mixed
  tagged_by  VARCHAR(20),          -- manual / keyword
  PRIMARY KEY (review_id, theme_id, tagged_by),
  FOREIGN KEY (review_id) REFERENCES reviews(review_id),
  FOREIGN KEY (theme_id)  REFERENCES themes(theme_id)
);

INSERT INTO apps (app_name, package_id) VALUES
 ('Blinkit','com.grofers.customerapp'),('Zepto','com.zeptoconsumerapp'),('Instamart','in.swiggy.android.instamart');
