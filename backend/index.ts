import app from './app.js'
import { connectDb } from './server.js'
import config from './config.js'
import { logger } from './utils/logger.js'

try {
  await connectDb()
  logger.info('[db] connected')
  app.listen(config.PORT, () => logger.info('Running on port ' + config.PORT))
} catch (error) {
  logger.error(`[db] connection failed: ${error}`)
  process.exitCode = 1
  setTimeout(() => process.exit(1), 500)
}