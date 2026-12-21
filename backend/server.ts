import mongoose from 'mongoose'
import config from './config.js'
import { logger } from './utils/logger.js'

const username = encodeURIComponent(config.MONGO_DB_USERNAME ?? '')
const password = encodeURIComponent(config.MONGO_DB_PASSWORD ?? '')

const uri = `mongodb+srv://${username}:${password}@clustermongo.wn3vaaa.mongodb.net/${config.MONGO_DB_NAME}?appName=ClusterMongo`
console.log(uri, "***");

export async function connectDb() {
  logger.info(
    `[db] connecting... username set: ${Boolean(username)}, password set: ${Boolean(password)}, db: ${config.MONGO_DB_NAME}`,
  )
  await mongoose.connect(uri, { serverSelectionTimeoutMS: 8000 })
}